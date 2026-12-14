# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/maelaozera/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/maelaozera/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A single reusable AI-video formula that keeps one original animated
character (Nila) recognizably identical in every shot, with a stable
voice, clean sound, and a polished finish. It covers a frozen reference
sheet with identity anchors, a fill-in shot prompt template, continuity
rules (fixed seed, reference image, LoRA/adapter weight, locked
wardrobe/props/backgrounds, multi-shot transitions), a fixed voice
profile with lip-sync timing and mix levels, QC/export settings, and a
short troubleshooting checklist for drift, flicker, voice shifts, and
lip-sync errors.

## Run

```bash
python3 main.py
```

Writes the formula (UTF-8, within the 1-1000 character gate) to
`/output/entry.txt`, falling back to `./entry.txt` if `/output` is not
writable.
