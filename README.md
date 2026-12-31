# Nevisar نویسار

Nevisar is a free Persian typeface by [Paarla Studio](https://paarlastudio.com), in Regular and Bold. It has open, even strokes, soft turns and the slanted dots of the reed pen. It also covers Arabic, Urdu and the Latin alphabets of Western, Central and Northern Europe, drawn with the same pen.

![Nevisar sample](documentation/nevisar.png)

- Web page: https://paarlastudio.com/fa/nevisar
- Licence: [SIL Open Font License 1.1](OFL.txt). Free for personal and commercial work.

## What is in it

- Persian, Arabic and Urdu letters with their joined forms, لا, vowel marks, and Persian and Arabic figures
- Google Fonts' Latin Core and Arabic Core character sets
- Figures of equal width for tables (`tnum`)
- Extra room between crowded dots, added automatically (`calt`)

## Files

| Folder | Contents |
| --- | --- |
| `fonts/ttf`, `fonts/otf`, `fonts/webfonts` | Ready fonts |
| `sources/*.ufo` | The font sources. Edit these in any UFO editor |
| `sources/drawing` | The Python drawings the UFO files were first made from |
| `sources/config.yaml` | Build settings |

## Build

On Linux or macOS, with Python 3.10 or newer:

```
make build
```

This makes a virtual environment and builds `sources/*.ufo` into `fonts/` with gftools builder. `make test` runs Google Fonts' checks and needs [fontspector](https://github.com/fonttools/fontspector).

On Windows, install `requirements.txt` and run `python scripts/build_local.py`.

`make sources` draws the UFO files again from `sources/drawing`. It replaces any edits made in the UFO files by hand.

## How it was made

**AI tools were used.** Paarla Studio directed the design and chose between versions. The letter shapes were written as Python drawings with Claude, an AI model made by Anthropic, then reviewed and corrected over ten versions. No outlines were taken from any other font.

An earlier trial followed the pen strokes of a page by Mirza Gholamreza Esfahani, a 19th century calligrapher, whose work is in the public domain. The proportions and flow of the final letters come from that study. The outlines were then drawn from scratch.

## Changes

- **1.000** First public version, Regular and Bold.
