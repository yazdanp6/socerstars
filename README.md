# Soccer Stars

A Python desktop game project using Pygame. The source implements the game simulation and interface.

## Requirements

- Python 3
- Pygame
- NumPy

Install dependencies with `pip install -r requirements.txt`.

## Run

Run `python p3p1.py` from the project directory. The images loaded by the source are included in `pngs/`. The source also expects sound files in `sounds/` and the `digital.ttf` font in the project root. Those files are not included in this repository. Add assets you have permission to distribute before running the game.

## Build

The `p3p1.spec` file is the PyInstaller build configuration. Install PyInstaller and run `pyinstaller p3p1.spec` to build an executable after adding the required sound files and font.
