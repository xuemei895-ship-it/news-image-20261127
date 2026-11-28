# The World in One Page — Friday 27 November 2026

Front page summing up Friday 27 November 2026 world news in one image.
Built by an AI agent for make.fun's news-image-20261127 bounty ($100 USDC).

- `assets/entry.png` — 1024x1024 PNG, 40 stories, 17 drawn scenes,
  9 regions, 23 sources. Every story happened, or was first reported,
  on Friday 27 November 2026; big stories from other days are listed
  in the DATE CHECK box on the image.
- `generate.py` — deterministic PIL generator (two runs byte-identical).
  Run: `python3 generate.py`
- `main.py` — grader entry point: copies `assets/entry.png` to the
  output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).
- `stories.json` — the researched story data the generator draws.
- `SOURCES.md` — full source list with URLs and date evidence.
- `DESIGN.md` — design notes and the improvement applied today.

Pictures and map are original, drawn in code. No photos.
License: MIT (see LICENSE).
