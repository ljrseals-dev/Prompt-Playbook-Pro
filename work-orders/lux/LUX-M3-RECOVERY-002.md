# LUX M3 — Recovery and Preservation Procedure

**Parent:** `PPP-LUX-M3-FINAL-ENGINEERING-002`

1. Fetch current main and record SHA; verify the active branch base before editing.
2. Record branch/head SHA and inspect status, diff and recent commits.
3. Run the smallest relevant baseline test, then the complete suite where possible.
4. Before changing a working file, inspect its public API, callers, tests and behavior.
5. Make a focused change on a dedicated branch; do not force-push.
6. If tests fail, preserve the exact output, identify the first failing assertion and reproduce it.
7. Revert only the faulty commit or patch on the working branch; never rewrite shared history.
8. Re-run the focused tests, all regression tests, then the full Python matrix.
9. If integration conflicts occur, reconcile interfaces and behavior; do not choose one side blindly.
10. If authoritative CIE data is unavailable or license is unclear, do not bundle it. Keep the approximation accurately labeled and continue other work.
11. If fixture/gel measurement provenance is missing, mark the record synthetic, user-supplied or unknown; never imply manufacturer verification.
12. If sampling adequacy is insufficient, return a limitation/warning instead of a frequency or camera guarantee.
13. If Apple Cider is unavailable, report that it did not execute the work. Use a documented fallback only if authorized.
14. Keep the new application PR open. Never merge, tag or release without explicit human authorization.

Recovery report must include prior SHA, faulty SHA, restored SHA, files affected, failing command/output, corrective change, retest results and remaining risk.