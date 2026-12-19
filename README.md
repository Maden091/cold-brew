[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/Maden091/cold-brew/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/Maden091/cold-brew/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# Salt-Kissed Nocturne Cold Brew

A minimal Python program that outputs a single-line cold brew recipe:

> Salt-Kissed Nocturne 1:6: 120g coarse Ethiopian, 720g 4C water, 14h fridge. Pinch 0.2g sea salt cuts bitterness; pour over ice 1:1.

## Usage

```bash
python3 main.py
```

By default, the program creates `/output` (if it does not exist), writes the recipe followed by a newline to `/output/entry.txt`, and prints the recipe to stdout.

To write to a different directory, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cold-brew-out python3 main.py
```

## Notes

- Requires only the Python standard library (`os`, `pathlib`).
- Written as a single-purpose entry for the 3-Minute Barista Cold Brew challenge.
- Licensed under the [MIT License](LICENSE).
