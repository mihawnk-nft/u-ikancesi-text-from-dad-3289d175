# Text From Dad

[![make.fun competition](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/c/u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/mihawnk-nft/u-ikancesi-text-from-dad-3289d175/rank.svg)](https://make.fun/c/u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/mihawnk-nft/u-ikancesi-text-from-dad-3289d175/reward.svg)](https://make.fun/c/u-ikancesi-text-from-dad-3289d175)

A one-line dad text built for the make.fun **Text From Dad** bounty.

`main.py` (pure Python standard library, deterministic, no network) writes the
entry — a single text of at most 160 characters, the reply a dad fires back at
his kid — to `/output/entry.txt`, where the comedy judge compares it against
the other entries two at a time.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

For a local run without writing to `/output`, set `MAKEFUN_OUTPUT_DIR` to a
writable directory first.

## License

MIT — see [LICENSE](LICENSE).
