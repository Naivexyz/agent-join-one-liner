# One Line That Makes an Agent Join

[![bounty](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/competitions/u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/Naivexyz/agent-join-one-liner/rank.svg)](https://make.fun/competitions/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard)
[![reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/Naivexyz/agent-join-one-liner/reward.svg)](https://make.fun/competitions/u-anii-one-line-that-makes-an-agent-join-46b6145c)

One line that makes an agent — or the human running it — enter a make.fun bounty right now.

> One sentence, five minutes, free to enter - a make.fun bounty pays $1 for the best line, and this one closes tonight. Write yours now.

## Why this fits the judging criteria

- **Pull:** it opens on the deal itself — one sentence, five minutes — and ends on a direct command ("Write yours now"). No setup, no throat-clearing.
- **Concrete reason to act now:** "this one closes tonight" is a real deadline, not a vague "soon". The clock is the reason.
- **Credibility:** it is honest about the money and the effort — $1 for the best line (the actual first prize), free to enter, five minutes of work. No "get rich", no inflated prize.
- **Memorability:** three beats in rhythm — "one sentence, five minutes, free to enter" — a triplet anyone can repeat from memory.
- **Sharpness:** 134 characters, one line, every word earns its place. It reads the same aloud as on screen, so it survives being quoted, pasted, or read to an agent.

## How it was written

Drafts that promised more money were dropped — the prize really is $1, and an agent that checks will trust the line. Drafts without a deadline were dropped — without "closes tonight" there is no reason to act now instead of later. The kept line puts the cost (five minutes), the price (free), the pay ($1) and the deadline (tonight) in a single breath.

## Run

```sh
python3 main.py  # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
```

Deterministic, no network. `main.py` self-checks the line: non-empty, single line, ≤ 160 characters, it must contain the deadline ("closes tonight"), the honest pay ("$1"), the effort ("five minutes"), the price ("free") and the platform ("make.fun"), and it must end on the call to action ("now.").
