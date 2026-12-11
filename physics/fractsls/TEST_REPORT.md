# V0.2 scale and rendering checks

Ran `node test-browser.mjs` with headless Chromium at 1440 × 1000 and a 390 px viewport. Set `CHROMIUM` to an executable path if the script cannot find Chromium. It loads the standalone HTML without external resources.

- 15/15 built-in instrument checks at the default and maximum visual hierarchy sizes.
- Root scale reaches both ±32 orders; numeric entry at −31.234 agrees with the slider. A change of scale leaves the paused proper time unchanged.
- A one-order plot window tracks the cursor at the edge; the 64-order view at maximum frequency uses more than 6,600 samples. Click-to-set scale, signed-log and linear amplitude modes work.
- Canvas measured 1620 × 1280 backing pixels at 2× and used 4× at the same layout in the maximum density setting.
- Depth increased from 1,093 to 9,841 nodes without moving existing nodes. Branch constraints also gave 5,461 nodes at B=4 and 8,191 at B=2.
- Cursor-anchored zoom beyond 5×, focus, camera reset, state projection, JSON export payload, defaults and mobile horizontal fit verified. No uncaught JavaScript errors.

These are instrument and interface checks only. The scale range has no calibration in meters or empirical validity claim.

# V0.1 instrument checks (historical)

Executed using headless Chromium and Playwright, loading the standalone HTML source into a page. The environment blocked file:// navigation (ERR_BLOCKED_BY_ADMINISTRATOR), so local file navigation itself was not tested. No external resources were needed for the page.

## Built-in checks (10/10 PASS; defaults and maximum graph size)
- Orthogonality of Q: max error 1.1e-16 at defaults.
- Analytic solution dx/ds = A x vs central finite difference: max error 8.3e-12 at defaults.
- Reference SR clock rates for beta=0, 0.6, 0.8, 0.99.
- Mass-shell identity for five speeds including 0.999c.
- Piecewise clock integration: 3 s at 0.6c plus 5 s at 0.8c gives 5.4 s proper time.
- Free-particle phase scale re-expression.
- Hierarchy count and depth cap.
- Seed reproducibility.
- UV/IR dimension profile limits.
- Scale vs clock integration independence.

## Browser interaction checks
- Paused +1 s at beta=0.8 → t=1.00 s, tau=0.60 s.
- Scale slider from 0 to 4 while paused → tau unchanged.
- Depth 6 and branch count 4 → 5,461 vertices; built-in checks still PASS.
- Switch to state projection → successful.
- Export JSON → download successful; node count, tau and matrix dimensions checked.
- Defaults/reset and step → successful.
- 390px mobile viewport → no horizontal overflow.
- JavaScript page errors: none in tested sequence.
- Implementation and research DAGs validated for unique IDs, parent references, topological order and depth rule.

These are mathematical and interface checks only. They are not empirical tests of a physical fractal universe, Objectivity, FOUNDATION, or BABE. No CUDA, WebGL physics solver or external project adapter is included. Rendering uses Canvas 2D with a 3D projection; performance depends on browser and graph size. A real-frame time clamp of 0.1 s prevents large integration jumps after stalls or resuming a tab, so actual elapsed wall time is not guaranteed during slow frames.
