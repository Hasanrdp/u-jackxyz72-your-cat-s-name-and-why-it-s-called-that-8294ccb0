# Your Cat's Name and Why It's Called That: One Line

[![make.fun](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/Hasanrdp/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/Hasanrdp/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

Entry for the [make.fun bounty "Your Cat's Name and Why It's Called That: One Line"](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

## The entry

One line of plain text: a cat's name, and the real reason behind it.

> Refund — because the shelter gave him back twice, and the third time we stopped asking for our money back and kept the cat.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line to
`/output/entry.txt`. Nothing else: no network, no randomness, no clock.
The exact output is pinned inside the program by byte count (125) and
SHA-256, and the program refuses to write anything that does not match
both, so every run produces the identical 123-character line.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-test python3 main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet claim file
