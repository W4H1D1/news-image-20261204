# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/W4H1D1/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/W4H1D1/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty **"Sum up 4 December's world news in one
image"** (`news-image-20261204`) — see the
[bounty page on make.fun](https://make.fun/bounty/news-image-20261204).

`main.py` (Python, standard library only) decodes `poster_b64.txt` —
the exact poster PNG bytes held as base64 text, so the repository stays
plain text — and writes them to `/output/entry.png` byte-for-byte, so
the grader's two sandbox runs produce identical bytes. The poster is
1024×1024 PNG, well under the 1 MiB cap, and needs no network.

## The image

A front-page poster that sums up Friday 4 December 2026 at a glance —
built for a judge who sees only the picture:

- **Lead story — Papua, Indonesia:** the unrest death toll rises to 62
  (39 in Wamena), with 69 injured and 11,111 people displaced.
- **Sarov, Russia:** a blast/fire at the Federal Nuclear Center kills
  five staff; officials say radiation levels are normal.
- **Gaza:** a stabilisation force could enter within 30–60 days.
- **Senegal–Atlantic:** TikTok removes content promoting deadly boat
  crossings to the Canary Islands; hundreds are reported dead or
  missing.
- *Also today (footer strip):* London and Paris denounce a
  Kremlin-published Burnham–Macron transcript as fake; Houthis strike
  a Saudi military base; the UN urges human control of nuclear
  weapons as AI advances.
- **Venezuela:** Edmundo González returns from exile.
- **Sydney:** 39°C in the first major summer heatwave, total fire bans.
- **Ukraine–EU:** about €1.8bn in new EU defence funding as Kyiv
  presses for interceptor missiles.

The poster is drawn programmatically by `build_poster.py` (Pillow) so
every headline and number stays crisp and legible. Rebuild it with:

```sh
python3 build_poster.py
```

## Sources for the day's headlines

- Just Security, *Early Edition: December 4, 2026* —
  https://www.justsecurity.org/166927/early-edition-december-4-2026/
- AP world news wire via 95.5 WSB —
  https://cmg-cmg-rd-20021-prod.cdn.arcpublishing.com/news/world/
- Open Chronicle, *Global News Brief: December 4, 2026* —
  https://openchronicle.org/2026/12/04/global-news-brief-december-4-2026-open-chronicle/
- The Brief, world news, 4 Dec 2026 —
  https://www.thebrief.news/en/standard/category/world

## License

MIT — see `LICENSE`.
