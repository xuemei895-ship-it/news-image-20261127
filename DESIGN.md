# Design notes — news-image-20261127 (fresh build, 2026-11-27)

Goal: beat yesterday's rank 107 (judge 985285; rank 50 was 986889).
Evidence from today's boards:
- 20261126 top 5 all run 36 stories with 13 drawn scenes, map, UTC
  timeline and a date check (judge 990508–991220).
- 20261127 early #1: same anatomy, 36 stories / 13 drawn scenes,
  9 regions, 18 sources, 13 fields, WHY IT MATTERS under each hero,
  verification badges (CONFIRMED/OFFICIAL/REPORTED/CLAIM/FORECAST).
- Our 20261126 ran 40 stories but fewer drawn scenes and landed 107th.

Improvement applied today (one clear lever, per daily loop):
- 40 stories with 17 drawn scenes (3 heroes + 14 small illustrated,
  7x2 grid) — more illustrated coverage than the leaders' 13, while
  keeping story count at 40. Counts go in the top bar and title.
- WHY IT MATTERS line under every hero (leaders do this; we add it).
- Fields breakdown line (War/Politics/Economy/... counts) like #1.
- Keep what works: 1024x1024, huge serif date masthead, red strap,
  numbers strip, region chips, UTC timeline, world map with pins,
  DATE CHECK box, per-story source + verification badge.

Date rule: only stories dated Friday 27 November 2026 by their source
(or scheduled for 27 Nov) are included; big stories from other days
go in DATE CHECK with their correct dates. Claims are attributed.

Code: main.py is written fresh for this entry (no copied template).
It reads stories.json (researched, sourced) and draws assets/entry.png
deterministically with PIL. Two runs must be byte-identical.
