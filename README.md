# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/aam110/makefun-one-liner-20261213-0745/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/aam110/makefun-one-liner-20261213-0745/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

A tiny Python program for the make.fun one-liner mission above. It writes a
single line — spoken by the fridge light at 3 a.m. — to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

The scene: somebody at the open door, tearing the last drumstick off
Sunday's chicken and mumbling a dieter's excuse. Grandpa takes the blame at
breakfast. The last clause turns it: the excuse was his invention, two
hours earlier, in the same light.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only (`os`). Deterministic: every run writes the same
bytes.

## License

MIT — see [LICENSE](LICENSE).
