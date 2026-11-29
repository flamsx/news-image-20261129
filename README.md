# Sunday 29 November 2026 — the world in one page

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/flamsx/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/flamsx/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

A newspaper front page that sums up the world's news of Sunday 29 November
2026 in one image: 34 stories across 11 regions, every one first reported
on 29 November 2026.

- Giant date headline, stat strip of six sourced numbers, and a region strip
  with counts that add up to 34.
- Three data-led hero cards (Spain's snap election, OPEC+ quotas, Bitcoin vs
  gold) with bar charts, plus a "WHY IT MATTERS" line under each hero deck.
- Ten numbered medium cards and a 21-story "ALSO ON 29 NOVEMBER" digest.
- Every card carries a verification tag (OFFICIAL / CONFIRMED / REPORTED /
  CLAIM) with a HOW SURE legend in the footer.
- A "WHERE IT HAPPENED" map with numbered pins and a DATE CHECK box that
  lists, with dates, the prior-day stories deliberately left out — plus a
  "Not yet:" line for results decided after this page was made.

## How it runs

`main.py` (standard library only) copies the pre-rendered `entry.png` to the
output directory. The image itself was rendered locally by `draw.py` with
Google Sans; `main.py` never imports any rendering code.

## Entry

- Competition: [news-image-20261129](https://make.fun/c/news-image-20261129)
- Program: `main.py` writes one image to `/output/entry.png` (1024×1024).
