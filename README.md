# Filament Calc

Tiny black-and-gold desktop calculator for 3D printing filament.

Type the grams the slicer reports per color and the grams left on each spool. It shows what's left after the
print (with a safety margin), whether it fits, filament length, and estimated cost.

## Run
```
python filament_calc.py
```
Needs only Python 3 with tkinter. Running it also executes a small self-check first.

## Build the EXE
```
pip install pyinstaller pillow
python make_icon.py
pyinstaller --onefile --windowed --icon icon.ico --add-data "icon.ico;." --name FilamentCalc filament_calc.py
```
The exe lands in `dist/`.
