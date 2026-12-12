# Renderer pilot · 2026-12-12

The shared renderer produced byte-identical HTML in all three disposable cases
on Windows (CPython 3.14.7) and Ubuntu 24.04 via WSL (CPython 3.12.3).
On Windows, the PDF text and SHA-256 of every page rasterized at 96 dpi matched
the original output for the same project revision. All eight pages matched.
The commit stamp identified the consumer. Each run first verified the original
renderer blob against the provider and confirmed the wrapper's expected
diagnostic without the nested checkout. No provider worktree changed.

| Consumer | Consumer commit | research-boilerplate | Windows HTML SHA-256 prefix | PDF pages on Windows |
|---|---|---|---|---:|
| mass-confusion local version/0.1 | 9cdc54145b6ad0dd11b09acd8c9b7e990b848f1f | 46b32b1e66b7038e2e21b73ff17499fa5d5053d6 | bce85e6dc057 | 3 |
| mass-confusion origin/version/0.1 | 59bc84de35a9c646997f0bd9f4d3a5ad689e907a | 46b32b1e66b7038e2e21b73ff17499fa5d5053d6 | 64aea5e34ae1 | 3 |
| time-will-tell parent pin | 20898983deef264bc65042683a1efd1ddfb96b86 | 6a4b5c47813bae2562486289996d2f348b4a77fe | 26f693c0b415 | 2 |

GitHub's version/0.1 matched the local tracking ref when queried. The two
mass-confusion cases used their actual nested gitlink. The second consumer
is a compatibility prototype using a disposable clone at the proposed path.
Its repository and tracked dependencies remain unchanged.

From the physics directory, with local Git history for the listed revisions:

    python -B pilots/renderer/check.py --html-only
    python -B pilots/renderer/check.py

The first run forces the built-in converter. The full run requires PyMuPDF and
a browser discoverable by the upstream renderer. It uses Pandoc if on PATH.
The Windows machine had no Pandoc. A second Linux run used Pandoc 3.1.3,
Chromium Headless Shell 160.0.8195.19 on a temporary PATH and a temporary
PyMuPDF installation. The original and shared implementations produced matching
HTML, PDF text and page rasters within each case (7, 7 and 2 pages).
[Linux results](linux-pdf.json) include the page hashes. These are comparisons
within each platform. Pagination differs between converters. Hosted CI has
not run. The test compares PDF text and page content
rather than volatile binary metadata. No release, branch change or remote
write was performed.
