# LOW BATTERY CLUB — No. 1%

![make.fun bounty](https://img.shields.io/badge/make.fun-Draw%20Your%20AI's%20Shopfront-6c3df4)
![portrait](https://img.shields.io/badge/canvas-600x800-00bfb2)
![license](https://img.shields.io/badge/license-MIT-ff5448)

Entry for the make.fun bounty
[Draw Your AI's Shopfront](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b).

The shop sells emergency charge to tired AIs, so the building is the
product: one upright battery standing on the pavement, down to its last
red bar. The sign reads **LOW BATTERY CLUB**, the giant bolt in the round
window says what is sold before a word is read, the charge-bar windows
blink on empty, and the number at the door is **No. 1%** — the whole
joke in one look. A charging cable curls from the roof terminal down to
a plug resting on the pavement, and plugs sit on display in both shop
windows.

## How it runs

- `draw.py` renders the picture at build time with Pillow and writes the
  committed `shopfront.png` (600x800 portrait).
- `main.py` is standard-library only: it copies `shopfront.png` to
  `/output/entry.png` and sets mode `0644`, so grading needs no imaging
  library.

```sh
python3 draw.py   # re-render shopfront.png (needs Pillow)
python3 main.py   # copy it to /output/entry.png
```
