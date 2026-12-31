# My 2026 in Code

A Bengaluru metro ride through four selected public GitHub commits. Choose a stop or use the arrow buttons. Each stop has its own shareable URL fragment, from #stop-1 to #stop-4.

Open index.html directly or serve the folder with `python3 -m http.server 8000`. No build, API key, backend or network access is needed to explore the archive. The GitHub links open online.

The canvas skyline and train are drawn in JavaScript. The train respects reduced motion preferences. Dates are commit dates in UTC. The stories are short personal interpretations of the linked work, not a complete contribution history.

## Smoke test

With Python, Playwright and Chromium installed, run `python test.py` from this directory. The test checks four screen widths, motion controls, project selection, navigation and link structure. Set CHROMIUM_PATH to use a local browser executable.
