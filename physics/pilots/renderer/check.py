"""Verify renderer migration in local, temporary Git copies. No network or commits."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT.parent / "lab/research-boilerplate"
SUB = "related/research-boilerplate"
WRAPPER = ROOT / "mass-confusion/tools/render.py"
CASES = (
    ("mass-confusion", "9cdc54145b6ad0dd11b09acd8c9b7e990b848f1f"),
    ("mass-confusion", "59bc84de35a9c646997f0bd9f4d3a5ad689e907a"),
    ("time-will-tell", "20898983deef264bc65042683a1efd1ddfb96b86"),
)
PYTHON = [sys.executable, "-B", "-X", "utf8"]


def require(test, message):
    if not test:
        raise RuntimeError(message)


def run(folder, *command, expected=0):
    proc = subprocess.run(command, cwd=folder, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=150,
                          env=dict(os.environ, GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0"))
    output = proc.stdout + proc.stderr
    require(proc.returncode == expected, f"{command}: exit {proc.returncode}: {output[-1800:]}")
    return proc.stdout.strip() if expected == 0 else output


def git(folder, *args):
    return run(folder, "git", *args)


def clone(source, dest, revision):
    git(dest.parent, "clone", "--quiet", "--no-checkout", "--no-hardlinks", str(source), str(dest))
    git(dest, "checkout", "--quiet", "--no-recurse-submodules", "--detach", revision)


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def render(repo, pdf):
    page = repo / "build/paper"
    short = git(repo, "rev-parse", "--short", "HEAD")
    if pdf:
        run(repo, *PYTHON, "tools/render.py", "build/paper.md")
    else:
        # Exercise the real entry point, but force its no-browser return path.
        script = """import shutil, os, sys, runpy
sys.path.insert(0, os.path.abspath('tools'))
os.path.isfile_original = os.path.isfile
os.path.isfile = lambda p: not str(p).endswith('.exe') and os.path.isfile_original(p)
shutil.which = lambda name: None
sys.argv = ['tools/render.py', 'build/paper.md']
runpy.run_path(sys.argv[0], run_name='__main__')"""
        output = run(repo, *PYTHON, "-c", script, expected=1)
        require("no browser found" in output, output)
    html = page.with_suffix(".html").read_bytes()
    require(f"DRAFT · {short}" in html.decode("utf-8"), "Consumer stamp missing from HTML")
    result = {"html_sha256": digest(html)}
    if pdf:
        import pymupdf
        with pymupdf.open(page.with_suffix(".pdf")) as doc:
            text = "".join(p.get_text() for p in doc)
            require(short in text and "DRAFT" in text, "Consumer stamp missing from PDF")
            result.update(pages=len(doc), text_sha256=digest(text.encode()),
                          page_sha256=[digest(p.get_pixmap(dpi=96).samples) for p in doc])
    return result


def check(source, revision, pdf):
    with tempfile.TemporaryDirectory(prefix="lab-render-") as directory:
        repo = Path(directory) / source
        clone(ROOT / source, repo, revision)
        pin = git(repo, "rev-parse", "HEAD:" + SUB) if source == "mass-confusion" else git(
            ROOT.parent, "rev-parse", "HEAD:lab/research-boilerplate")
        require(git(repo, "rev-parse", "HEAD:tools/render.py") == git(
            TOOLS, "rev-parse", pin + ":tools/render.py"), "Different renderer implementations")
        reference = render(repo, pdf)
        for suffix in (".html", ".pdf"):
            (repo / "build/paper").with_suffix(suffix).unlink(missing_ok=True)
        shutil.copyfile(WRAPPER, repo / "tools/render.py")
        error = run(repo, *PYTHON, "tools/render.py", "build/paper.md", expected=1)
        require("git submodule update --init -- " + SUB in error, error)
        if source == "mass-confusion":
            git(repo, "-c", f"submodule.{SUB}.url={TOOLS.as_posix()}",
                "submodule", "update", "--init", "--checkout", "--", SUB)
        else:
            # Prototype a second consumer without changing its tracked gitlinks.
            (repo / SUB).parent.mkdir(exist_ok=True)
            clone(TOOLS, repo / SUB, pin)
        require(git(repo / SUB, "rev-parse", "HEAD") == pin, "Wrong tools pin")
        current = render(repo, pdf)
        require(current == reference, f"Output changed: {reference} vs {current}")
        require(not git(repo / SUB, "status", "--porcelain"), "Renderer changed supplier checkout")
        return {"consumer": source, "revision": revision, "provider": pin, **current}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html-only", action="store_true", help="Force built-in HTML, skip PDF.")
    args = parser.parse_args()
    results = [check(name, rev, not args.html_only) for name, rev in CASES]
    print(json.dumps({"system": platform.system(), "python": platform.python_version(),
                      "pandoc_on_path": bool(shutil.which("pandoc")),
                      "wrapper_sha256": digest(WRAPPER.read_bytes()), "passed": results}, indent=2))
