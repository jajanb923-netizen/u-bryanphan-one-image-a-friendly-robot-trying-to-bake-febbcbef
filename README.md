# Masterpiece, Obviously

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/jajanb923-netizen/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/jajanb923-netizen/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

A tiny kitchen robot, dusted in flour from its askew chef hat to its
little feet — flour handprint and all — lifts its sourdough overhead
like a trophy, eyes closed in pure pride. The loaf has other ideas:
one side ballooned into a golden dome, the other collapsed into a
pale droop sliding off the board. The robot has not noticed. It is,
obviously, a masterpiece.

Built for the
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
competition on make.fun: one square 1024×1024 picture, judged on
character charm, comedic timing and visual clarity.

## How it runs

`entry.png` is the finished picture. `main.py` (Python standard
library only, no network) copies it to `/output/entry.png` — or into
`$MAKEFUN_OUTPUT_DIR` when that variable is set — and verifies the
copy is byte-identical, a whole PNG, exactly 1024×1024 and within
the 1 MiB gate.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
