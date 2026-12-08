# Stranger Smile

[![Bounty](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![Rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/muherilobak-web/stranger-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![Reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/muherilobak-web/stranger-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

One sentence that makes a stranger smile — an entry for the [make.fun bounty](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

## How it works

`main.py` is a small deterministic program. It writes a single sentence (max 280 characters, no links, no wallet addresses) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. Before writing, it validates the sentence: non-empty, a single line, 1–280 characters, exactly one sentence-ending mark, no links, no dotted abbreviations. After writing, it sets the file mode to 0644.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
