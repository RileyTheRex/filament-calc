<div align="center">

# 🦊 Filament Calc

### How much of the spool will this print use?

![Windows](https://img.shields.io/badge/Windows-EXE-d4af37?style=for-the-badge&labelColor=0b0b0b)
![Python](https://img.shields.io/badge/Python-3-d4af37?style=for-the-badge&labelColor=0b0b0b)
![Free](https://img.shields.io/badge/Dependencies-none-d4af37?style=for-the-badge&labelColor=0b0b0b)

</div>

<p align="center">
  <img src="docs/example-fits.png" width="260" alt="250 g spool, 20.9 g print: 8.4% used">
  <img src="docs/example-kg.png" width="260" alt="1 kg spool, 120 g print: 12% used">
  <img src="docs/example-over.png" width="260" alt="Print bigger than spool turns red">
</p>

---

## ⚙️ What it does

1. ⚖️ Enter your **spool size**, in **grams or kilograms**.
2. 🔥 Enter how much the **print will use** (your slicer shows this), also in **g or kg**.
3. 📊 Get the **percentage of the spool** that print uses, plus a bar and the grams left over.

If the spool can't cover the print, the bar turns **red** and tells you how short you are.

| Spool | Print | Result |
|:-----:|:-----:|:-------|
| 250 g | 20.9 g | **8.4%** used · 229.1 g left |
| 1 kg | 120 g | **12%** used · 880 g left |

## 🚀 Get it

- **EXE:** download `FilamentCalc.exe` from the [latest release](../../releases/latest) and run it.
- **Python:** `python filament_calc.py` (nothing to install)

## 🛠️ Build the EXE

```
pip install pyinstaller pillow
python make_icon.py
pyinstaller --onefile --windowed --icon icon.ico --add-data "icon.ico;." --name FilamentCalc filament_calc.py
```

<sub>🤖 Vibe coded with Claude.</sub>
