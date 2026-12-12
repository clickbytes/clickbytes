"""The status files list every project of a domain and keep the hand-written notes.

    python -m unittest scripts/test_status.py
"""

import json
import contextlib
import io
import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from subprocess import CompletedProcess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import status as S  # noqa: E402
import compile as C  # noqa: E402


class StatusTest(unittest.TestCase):
    def setUp(self):
        # Formatting tests need only the catalog, never real findings.
        self.enterContext(patch.object(S, "finding", return_value=None))

    def test_every_repository_in_one_domain(self):
        names = [r["name"] for d in S.load_domains() for r in d["repos"]]
        self.assertEqual(len(names), len(set(names)))

    def test_domain_page_lists_every_project(self):
        for dom in S.load_domains():
            page = S.domain_page(dom, {})
            for r in dom["repos"]:
                self.assertIn("](https://github.com/clickbytes/%s)" % r["name"], page)
                self.assertIn("`%s`" % r["path"], page)

    def test_notes_are_kept(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.md")
            S.write(p, "generated\n" + S.NOTES_START + "\nmy note\n" + S.NOTES_END + "\n")
            self.assertEqual(S.notes_of(p, "default"), "my note")
            self.assertEqual(S.notes_of(os.path.join(d, "missing.md"), "default"), "default")

    def test_table_rows_have_whole_cells(self):
        for dom in S.load_domains():
            for line in S.domain_page(dom, {}).split("\n"):
                if line.startswith("| ["):
                    self.assertEqual(line.count(" | "), 7, line)


class PartialStatusTest(unittest.TestCase):
    def setUp(self):
        self.domain = {"id": "test", "title": "Test", "scope": "test", "repos": [
            {"name": name, "path": "test/" + name, "role": "fixture"} for name in ("Public", "Extra")]}
        self.good = {"name": "Public", "isPrivate": False, "pushedAt": "2026-01-03T00:00:00Z",
                     "pullRequests": {"totalCount": 2}, "issues": {"totalCount": 0},
                     "defaultBranchRef": {"name": "main", "target": {
                         "oid": "a" * 40, "committedDate": "2026-01-02T00:00:00Z"}},
                     "modules": None}
        self.error = {"path": ["r1"], "type": "NOT_FOUND", "message": "secret-text"}
        self.partial = {"data": {"r0": self.good, "r1": None}, "errors": [self.error]}

    def response(self, data, code=1):
        return CompletedProcess([], code, json.dumps(data).encode(), b"secret-text")

    def test_partial_preserves_historical_columns_index_and_managed_pins(self):
        with tempfile.TemporaryDirectory() as root, patch.multiple(
                S, ROOT=root, README=os.path.join(root, "README.md"), OVERVIEW=os.path.join(root, "STATUS.md"),
                DOMAINS=os.path.join(root, "domains.json"), CACHE=os.path.join(root, "findings")):
            S.write(S.DOMAINS, json.dumps({"domains": [self.domain]}))
            S.write(os.path.join(root, "registry", "public-scope.json"),
                    json.dumps({"historical_when_unlisted": ["Extra"]}))
            S.write(os.path.join(root, "registry", "lab-links.json"),
                    json.dumps({"Public": {"pin": "b" * 40}}))
            old = {"Extra": {"prs": 5, "issues": 3, "pushed": "2025-12-10", "submodules": ["Project"]}}
            S.write(S.README, S.index([self.domain], old, {}))
            page = os.path.join(root, "test", "STATUS.md")
            S.write(page, S.domain_page(self.domain, old))
            stderr = io.StringIO()
            with patch.object(S, "public_repos", return_value=["Public"]), patch.object(
                    S.subprocess, "run", return_value=self.response({"data": {"r0": self.good}}, 0)) as gh, \
                    contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(S.main(["--pin"]), 0)
                self.assertEqual(gh.call_count, 1)
                self.assertNotIn("Extra", gh.call_args.args[0][-1])
            self.assertIn("retaining historical status", stderr.getvalue())
            self.assertIn("managed pins preserved", stderr.getvalue())
            self.assertNotIn("secret-text", stderr.getvalue())
            self.assertIn("| 5 | 3 | 2025-12-10 |", S.read(page))
            self.assertIn("| 2 | 0 | 2026-01-03 |", S.read(page))
            self.assertIn("| 7 | 3 | 2026-01-03 |", S.read(S.OVERVIEW))
            self.assertIn("| Project |", S.read(S.README).split("Extra](https://")[-1])

    def test_public_failure_and_missing_credentials_abort_before_writes(self):
        for listing in (None, ["Public", "Extra"]):
            with patch.object(S, "load_domains", return_value=[self.domain]), patch.object(
                    S, "public_repos", return_value=listing), patch.object(
                    S.subprocess, "run", return_value=self.response(self.partial)), patch.object(
                    S, "write") as write, self.assertRaises(SystemExit) as exc:
                S.main(["--pin"])
            write.assert_not_called()
            self.assertIn("public" if listing else "credentials", str(exc.exception))
            self.assertNotIn("secret-text", str(exc.exception))

    def test_invalid_aliases_global_errors_and_missing_data_fail_closed(self):
        for body in ({"data": {"r0": dict(self.good, name="Other")}},
                     {"data": {"r0": dict(self.good, isPrivate=True)}},
                     {"data": {"r0": self.good}, "errors": [{"message": "secret-text"}]},
                     {"data": {"r0": self.good}, "errors": [dict(self.error, type="RATE_LIMITED")]},
                     {"data": {"r0": None}}, {}):
            with patch.object(S.subprocess, "run", return_value=self.response(body, 0)), \
                    self.assertRaises(SystemExit) as exc:
                S.live(["Public", "Extra"], {"Extra"})
            self.assertNotIn("secret-text", str(exc.exception))

    def test_private_result_omitted_even_with_access(self):
        data = {"r0": self.good, "r1": dict(self.good, name="Extra", isPrivate=True)}
        with patch.object(S.subprocess, "run", return_value=self.response({"data": data}, 0)):
            self.assertEqual(list(S.live(["Public", "Extra"], {"Extra"})), ["Public"])
        with patch.object(S.subprocess, "run", return_value=self.response(self.partial)):
            self.assertEqual(list(S.live(["Public", "Extra"], {"Extra"})), ["Public"])

    def test_unknown_counts_not_zero_and_invalid_heads_never_pinned(self):
        text = S.overview([self.domain], {"Public": {"prs": 1}}, [])
        self.assertIn("| – | – |", text)
        with patch.object(S.subprocess, "run") as git, contextlib.redirect_stderr(io.StringIO()):
            S.pin([self.domain], {"Public": {"head": "a" * 40}, "Extra": {"head": "0" * 40}})
            git.assert_called_once()
            self.assertEqual(git.call_args.args[0][-1], "160000,%s,test/Public" % ("a" * 40))

    def test_public_workflow_with_and_without_private_visibility(self):
        private = ["UUL", "ASAP-SPACE-FINGERPRINTS"]
        scope = S.read(os.path.join(S.ROOT, "registry", "public-scope.json"))
        cfg = json.loads(C.read(C.CONFIG))
        self.assertFalse(cfg["include_private"])
        for extended in (False, True):
            with self.subTest(extended=extended), tempfile.TemporaryDirectory() as root:
                self.workflow(root, cfg, scope, private, extended)

    def workflow(self, root, cfg, scope, private, extended):
        domain = dict(self.domain, repos=[{"name": name, "path": "test/" + name, "role": "fixture"}
                                         for name in ["FEVER", *private]])
        readme = os.path.join(root, "README.md")
        cache = os.path.join(root, "findings")
        output = os.path.join(root, "github_output")
        projects = [{"name": name, "url": "https://github.com/clickbytes/" + name,
                     "description": "hidden-body" if name in private else "empty public project",
                     "isPrivate": name in private, "isArchived": False, "isFork": False,
                     "pushedAt": None, "isEmpty": name == "FEVER"} for name in ["FEVER", *private]]
        old = {name: {"prs": 0, "issues": 1, "pushed": "2026-01-03"} for name in private}
        with contextlib.ExitStack() as stack:
            stack.enter_context(patch.dict(os.environ, {"GITHUB_OUTPUT": output, "GH_TOKEN": "fixture-only"}))
            stack.enter_context(patch.multiple(C, README=readme, CACHE=cache,
                                               HIGHLIGHTS=os.path.join(root, "highlights.json")))
            stack.enter_context(patch.multiple(S, ROOT=root, README=readme, CACHE=cache,
                DOMAINS=os.path.join(root, "domains.json"), OVERVIEW=os.path.join(root, "STATUS.md")))
            S.write(os.path.join(root, "registry", "public-scope.json"), scope)
            S.write(S.DOMAINS, json.dumps({"domains": [domain]}))
            S.write(readme, S.index([domain], old, {}) + "\n")
            page = os.path.join(root, "test", "STATUS.md")
            S.write(page, S.domain_page(domain, old).replace("– | – | – | 0", "– | 12 | 0 | 0"))
            S.write(os.path.join(cache, "UUL.json"), json.dumps({"hypothesis": "hidden-body"}))
            stdout = stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            stderr = stack.enter_context(contextlib.redirect_stderr(io.StringIO()))
            with patch.object(C, "run", return_value=self.response(projects if extended else projects[:1], 0)) as gh:
                self.assertEqual(C.main(["--no-llm"]), 0)
                self.assertEqual(gh.call_count, 1)
                self.assertIn("public", gh.call_args.args[0])
            self.assertEqual(S.read(output).strip(), "failed=")
            public = dict(self.good, name="FEVER", defaultBranchRef=None)
            with patch.object(S.subprocess, "run", side_effect=[
                    self.response(projects[:1], 0), self.response({"data": {"r0": public}}, 0)]) as gh:
                self.assertEqual(S.main(["--pin"]), 0)
                self.assertEqual(gh.call_count, 2)
                for name in private:
                    self.assertNotIn(name, gh.call_args.args[0][-1])
                    self.assertIn("retaining historical status and pin for " + name, stderr.getvalue())
            self.assertEqual(S.read(page).count("| 12 | 0 | 0 | 1 |"), 2)
            self.assertIn("empty public project", S.read(readme))
            reports = S.read(readme) + S.read(page) + stdout.getvalue() + stderr.getvalue()
            for secret in ("hidden-body", "fixture-only", "secret-text"):
                self.assertNotIn(secret, reports)


class ReportPrivacyTest(unittest.TestCase):
    def test_public_report_uses_only_permitted_cache(self):
        names = ["Public", "UUL", "ASAP-SPACE-FINGERPRINTS"]
        domain = {"id": "test", "title": "Test", "scope": "test", "repos": [
            {"name": name, "path": "test/" + name, "role": "fixture"} for name in names]}
        records = {n: {"hypothesis": f"hypothesis-{i}", "_index": {"pushed": f"209{i}-02-01"},
                       "claims": [{}] * (170 + i), "open_questions": [{"title": f"question-{i}"}]}
                   for i, n in enumerate(names)}
        for offline in (False, True):
            with self.subTest(offline=offline), contextlib.ExitStack() as stack:
                outputs = {}
                captured = io.StringIO()
                stack.enter_context(contextlib.redirect_stdout(captured))
                stack.enter_context(contextlib.redirect_stderr(captured))
                stack.enter_context(patch.object(S, "load_domains", return_value=[domain]))
                stack.enter_context(patch.object(S, "write", side_effect=outputs.__setitem__))
                stack.enter_context(patch.object(S, "notes_of", return_value="keep-this-note"))
                stack.enter_context(patch.object(S, "historical", return_value={"historical": True}))
                stack.enter_context(patch.object(S.subprocess, "run", side_effect=AssertionError))
                listing = stack.enter_context(patch.object(S, "public_repos", return_value=names[:1]))
                live = stack.enter_context(patch.object(S, "live", return_value={"Public": {}}))
                splice = stack.enter_context(patch.object(S, "splice_index"))
                cache = stack.enter_context(patch.object(S, "finding", side_effect=records.get))
                self.assertEqual(S.main(["--offline"] if offline else []), 0)
                rendered = captured.getvalue() + "".join(outputs.values())
                self.assertIn("keep-this-note", rendered)
                if offline:
                    listing.assert_not_called()
                    live.assert_not_called()
                    splice.assert_not_called()
                for i, name in enumerate(names):
                    markers = (f"hypothesis-{i}", f"209{i}-02-01", f"| {170+i} |", f"question-{i}")
                    self.assertEqual([m in rendered for m in markers], [i == 0] * 4)
                self.assertEqual({call.args[0] for call in cache.call_args_list}, {"Public"})
                self.assertIn("| 170 | 0 |", outputs[S.OVERVIEW])
                self.assertIn("2090-02-01", outputs[S.OVERVIEW])


if __name__ == "__main__":
    unittest.main()
