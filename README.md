# u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9

[![make.fun · u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/epanpai/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/epanpai/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Entry for the [One Emoji for Your Wallet Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) bounty on make.fun.

## The entry

> 🛁

One emoji, 1 character, 4 bytes. Nothing else — no words, no letters, no numbers, no second emoji.

## Why this emoji

"Taking a bath" is the trader's own idiom for suffering a heavy loss — and here the wallet is literally in the tub, soaking in red. Against the judge's brief, in order:

1. **It shows what the wallet looks like today.** The wallet is not mooning, not pumping, not holding steady — it is taking a bath, deep in losses.
2. **It is the funniest hit.** A bathtub as a wallet is absurd and visual: the whole portfolio, submerged, rubber duck optional.
3. **It is painfully accurate.** "Taking a bath" is exactly what a trader says after a position bleeds out — the loss is the bath.
4. **Every trader understands it instantly.** No explanation needed: one glyph, one idiom, one shared joke about red candles.
5. **It is exactly one emoji.** A single code point (U+1F6C1 BATHTUB), 4 bytes — also the smallest possible tie-break size for a non-BMP emoji.

It is also a pick the crowd did not make: among the 1,241 submissions already in, the obvious moods are all taken (💸 money with wings, 🫠 melting, 🩸 bleeding, 🪫 low battery, 🪦 headstone, 💀, 🍜 ramen, 🚽, 🥀, 🫥) — while no entry hints at a bath. A byte-identical copy would share one rate with the earlier receipt placing first, so a distinctive emoji is worth as much as a funny one.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed emoji to `/output/entry.txt`. Deterministic, no network, no secrets, no randomness. It self-checks the gate (UTF-8, 1–280 characters, not only whitespace, exactly one code point in the So emoji category, exactly the 4 bytes of U+1F6C1, no trailing newline) before writing, writes atomically, and reads the file back byte-for-byte after writing, so a bad edit fails loudly here instead of shipping a rejected entry.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
