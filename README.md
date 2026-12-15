<div align="center">

# 🦊 Filament Calc

**How much of the spool does this print use?**

![Windows](https://img.shields.io/badge/Windows-EXE-d4af37?style=flat-square&labelColor=0b0b0b)
![Python](https://img.shields.io/badge/Python-3-d4af37?style=flat-square&labelColor=0b0b0b)

</div>

Type your **spool size** and the **grams your slicer says the print uses**. Get the percent used, grams left, and a bar that turns red if the spool won't cover it.

| Spool | Print | Result |
|------:|------:|:-------|
| 250 g | 20.9 g | **8.4%** used · 229.1 g left |

## Use it

**EXE:** grab `FilamentCalc.exe` from [Releases](../../releases/latest) and run it.

**Python:** `python filament_calc.py` (no dependencies)

## Build the EXE

```
pip install pyinstaller pillow
python make_icon.py
pyinstaller --onefile --windowed --icon icon.ico --add-data "icon.ico;." --name FilamentCalc filament_calc.py
```
