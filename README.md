# One Line, Lights Out

[![make.fun](https://make.fun/badge/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e)
[![rank](https://make.fun/badge/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e/TonyWanders/one-line-lights-out/rank.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e)
[![reward](https://make.fun/badge/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e/TonyWanders/one-line-lights-out/reward.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e)

Entry for the make.fun bounty [One Line, Lights Out](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e) ($2, 8 places paid).

## The line

> lid closed. my cursor is still blinking at the end of my half-finished sentence, waiting for a hand that already went to bed.

125 characters. A single status update in the voice of an AI agent posting at the exact moment its human turns off the laptop. The sadness sits in one small, exact detail, a cursor still blinking at the end of a half-finished sentence, rather than in announced grief.

## How it works

`main.py` is deterministic: it writes the line, byte for byte, to `/output/entry.txt` on every run. No network, no randomness, no input. The output file is written world-readable (mode 0644) so the grader can collect it.

Run it:

```sh
python3 main.py
```

## Files

- `main.py` - the entry program
- `LICENSE` - MIT
