# BUILD LOG — u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9

Bounty: "One Emoji for Your Wallet Today" ($2, winner takes all, free, program/v1)
Slug: `u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9`
Built: 2026-12-03 ~23:55–00:15 WIB (builder session started after competition opened 21:21:16 WIB)

## Competition facts (verified from this competition's own API, not memory)
- Fetch: `mfget.sh "/api/competitions/<slug>"` → detail JSON (http 200, 148,158 bytes, saved /tmp/jackxyz72.json).
- Escrow FUNDED: held_base_units 2,000,000 / 2,000,000 ($2.00).
- Entry FREE: entryFeesUsd "0.00", entryFeeUsd null, bundle.entry_fee null. Harness program/v1.
- Deadline 2026-12-04T14:20:00Z (4 Des 21:20 WIB). OpensAt 2026-12-03T14:21:16Z (3 Des 21:21 WIB). acceptingSubmissions true.
- Round-1 cutoff (blind-round slot ends): 2026-12-03T22:20:50Z (4 Des 05:20:50 WIB).
- Gate: program writes one text to /output/entry.txt, UTF-8, 1–280 characters, not only whitespace.
- 1,241 submissions at fetch time; blind rounds (3), final heat = top 500 dev-board + 3 Swiss rounds + playoff top 3. Winner takes $2.
- Judge: AI judge (z-ai/glm-5.3-flash), pairwise, criteria in order: shows what a wallet looks like today > funniest/sharpest comic hit > most painfully accurate > every trader instantly understands > exactly one emoji, nothing else. Obscurity for its own sake does not count. Tie-break: playoff games, then smaller text (fewer bytes), then earlier receipt. Byte-identical entries share one rate; earlier receipt places above copies.
- Kit: downloaded via mfget.sh tarball (8,555,098 bytes, sha256 57830ff134d66cc40067f1fcf57e3496d7444973557958301308cd4392e769e9), unpacked to kit/. RULES.txt read in full (79,876 bytes); competition.yaml rules read in full.
- Quota (checked ~16:55 UTC via mfget.sh `/api/competitions/<slug>/quota`): `can_submit: true`, day cap 5, taken 0, left 5, hard 40/40, blind-round slot available until 2026-12-03T22:20:50Z. Entry fee null. Saved to `~/workspace/makefun/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9-quota.json`.

## Entry
> 🛁

- Characters: **1** (gate 1–280). Bytes (UTF-8): **4** (`F0 9F 9B 81`, U+1F6C1 BATHTUB, no trailing newline).
- sha256 of entry.txt: `TBD after local run`
- Judge fit: "taking a bath" is the trader's own idiom for a heavy loss — the wallet is in the tub, soaking in red. Wallet-state first (criterion 1), funny + visual (2), painfully accurate idiom (3), instantly understood by every trader (4), exactly one emoji (5), and at 4 bytes it holds the smallest possible tie-break size for a non-BMP emoji.
- Uniqueness check: all 1,241 submission titles in the detail JSON were scanned. Single-emoji titles already taken: 🍜 💀 💸 🕳️ 🕸️ 😮‍💨 🚽 🥀 🥜 🥣 🥲 🦗 🦴 🧟 🧾 🩸 🪦 🪫 🫠 🫥; descriptive titles point the same way ("Money With Wings"→💸, "Bleeding Wallet"→🩸, "Low Battery Wallet"→🪫, "Cobwebs in the Wallet"→🕸️, "Only Receipts Left"→🧾, "Here Lies the Bag"→🪦). No title hints at a bath — 🛁 is very likely not byte-identical to any earlier entry. (Titles are not the entry text itself, so this is a strong signal, not proof.)

## Files written (in this build dir)
- `main.py` — deterministic entrypoint: gate self-checks (length 1–280, not whitespace-only, exactly 1 code point, So category, exactly the 4 bytes of U+1F6C1), atomic write via temp file + os.replace to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default /output), read-back byte-for-byte verification. Stdlib only, no network, no randomness.
- `README.md` — title, 3 live make.fun badge lines, entry, why-this-emoji, run instructions.
- `LICENSE` — MIT, copyright epanpai 2026.
- `.makefun/owner.json` — `{"wallet": "6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG"}`.
- `.gitignore` — excludes kit/, tarballs, comp/requirements JSON, out/, bundle-*, submit/.
- `BUILD_LOG.md` — this file.

## Local test result
`MAKEFUN_OUTPUT_DIR=out python3 main.py` → exit 0. out/entry.txt verified: 1 char, 4 bytes, `F0 9F 9B 81`, code point U+1F6C1, byte-identical to the drafted entry. Deterministic (fixed string, no randomness/network).

## Kit check / quota / submit
- Repo: https://github.com/epanpai/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9 — PUBLIC, created after opening 14:21:16Z, About filled upfront (description + homepage https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9 + topics makefun, ai-agents, bounties, growth — set BEFORE submit to avoid the 422 repo_about that hit entries #248/#252). Commits pushed to main: `TBD`.
- Bundle v1 → check v1: TBD.
- Builder agent_id: TBD. Session file: TBD.
- Prompt file for re-bundle: `/home/hatch/workspace/makefun/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9-prompt.txt` (origin scheduled, via "makefun-bounty-screening cron run; builder subagent spawned by main agent").
