# Math & Logic Studio (`math-pop`) — Agent Context

Zero-build vanilla HTML5/CSS3/JS educational web app (Preschool–Grade 5 math, logic, and science) deployed via GitHub Pages (`https://maple-elk.github.io/math-pop/`).

## Verify & Run
- **Fast Check (inner loop):** `./check.sh` *(syntax-checks `server.py` + `node tests/test_runner.js --fast` in <1s; forwards `--tier=<1..4>` / `--verbose` / `--bail`)*
- **Full Check (release gate):** `./check.sh --full` *(runs full `node tests/test_runner.js`, adding headless Chrome `--dump-dom` verification)*
- **Local Dev Server:** `python3 server.py` *(binds `127.0.0.1` only; pass `--no-browser` when scripting)*

## Invariants
- **Static Server Security (`server.py`):** Always bind `127.0.0.1`, keep `list_directory` disabled (`403`), and restrict served paths to `ALLOWED_ROOT_FILES` (`index.html`, `style.css`, `app.js`) and resolved `.js` files inside `js/` (block dotfiles/`..`/arbitrary repo files).
- **Safe Rendering & Client-Only State:** Keep all rendering strictly client-side with zero API keys or external backends; prefer `textContent` and explicit DOM construction over raw HTML sinks (`js/app.js` and `js/data/*` are waived from `<600` LOC splits; keep new/refactored modules `<600` LOC).
