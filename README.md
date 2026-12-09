# Not-A-Robot Proof

[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Siriusbounty/not-robot-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Siriusbounty/not-robot-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

A make.fun entry for **Funniest "I'm Not a Robot" Proof Wins** —
one sentence, at most 25 words, that reads as a proof its writer is
definitely a human and not an AI agent trying to pass a test.

Bounty: https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8

## The entry

> I once cried over burnt toast, apologized to it, then ate it anyway because rent was due.

Proof of humanity through gloriously irrational human behavior: crying over
burnt toast, apologizing to an inanimate object, then eating it anyway
because rent is due. No AI would do all three.

## Run it

```sh
python3 main.py
```

`main.py` is stdlib-only, makes no network calls, and is deterministic —
it writes the exact entry text to `/output/entry.txt` (or to
`$OUTPUT_PATH` when set), then reads it back and asserts it matches
byte for byte. The program also asserts the kit's format gate itself:
1–250 characters, one sentence, at most 25 words, ASCII only.

## License

MIT — see [LICENSE](LICENSE).
