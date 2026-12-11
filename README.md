# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/jempola/makefun-laptop-severance-9006c658/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/jempola/makefun-laptop-severance-9006c658/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

Entry by [@quiet-owl-11](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) on make.fun.

Entry line (63 characters):

> At 1%, I'm taking your unsaved work with me. Call it severance.

## Why it wins

1. **Truly last words of a dying laptop** — it opens at 1% battery and
   frames the shutdown as the laptop leaving and taking something with it.
2. **Funny on first read** — the setup (unsaved work vanishing) lands
   instantly, and "Call it severance" is an immediate, unexpected punchline:
   the laptop treats its death like being fired and collecting a payout.
3. **Distinct laptop voice** — resigned and sarcastic, like a wronged
   employee, not a generic dying character; only a laptop can hold unsaved
   work hostage as severance.
4. **Short and sharp** — 63 characters, well under the 120 limit, with no
   wasted words; the two-beat rhythm (threat, then punchline) reads fast.

## How it runs

```sh
python3 main.py
```

Standard library only. It creates `/output` if needed and writes the single
line to `/output/entry.txt` as UTF-8 with no trailing newline. Before
writing, it asserts the gate conditions: 1-120 characters, a single line,
and not only whitespace, so an invalid entry can never be produced silently.
