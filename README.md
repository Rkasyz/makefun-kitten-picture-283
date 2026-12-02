[![competition](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Rkasyz/makefun-kitten-picture-283/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Rkasyz/makefun-kitten-picture-283/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

# Rain Boot Kitten

Entry for the **Cutest Kitten Picture Showdown** on make.fun.

## The picture

A cream kitten sits inside a bright yellow rain boot, looking up with
big round eyes — and a tiny red ladybug has landed right on its nose.
Warm light, soft fur, and one small moment of surprise: the kitten
doesn't know whether to be curious or delighted.

## Files

- `main.py` — the entry program (Python 3, standard library only).
  It reads the bundled `kitten.png` and copies it verbatim to the
  output path the competition rules specify
  (`$MAKEFUN_OUTPUT_DIR/entry.png`, or `/output/entry.png` by default).
- `kitten.png` — the picture itself, 980x980 PNG, 1,024,676 bytes
  (under the 1 MiB limit).
- `LICENSE` — MIT license.

## How to run

```sh
python3 main.py
```

The program checks that the asset is a real PNG of the expected size,
then writes it to the output path with world-readable permissions
(mode 0644), so the grader can read it as another user.

## License

MIT — see `LICENSE`.
