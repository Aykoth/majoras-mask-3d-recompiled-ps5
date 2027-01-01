# Building from source

Needed: Linux, Python 3, CMake, Ninja, LLVM tools, FFmpeg, `unsquashfs`, and a PS5 kit with static Mesa RADV (see `PS5-KIT-NOTICE.md`). One file needs almost 4 GB of memory, so the large step runs one job at a time. A full build takes more than an hour.

1. Download TriAevum's official Linux AppImage of Moonfall Curse, version v0.5.0-alpha.1, from its release page.
2. Take the translated source out of it. This does not run the AppImage:
   ```
   bash scripts/extract-release.sh Moonfall_Curse.AppImage pkg title-src
   ```
3. Put `code.bin` and `exheader.bin` of your own European game in one folder. TriAevumForge leaves them in `data/sources/<id>/`. They are needed to generate the function registry and are never part of this repository.
4. Build:
   ```
   PS5_KIT=/opt/ps5-sdk bash scripts/build-release-mm3d.sh title-src my-dump-folder
   ```
The app is then in `out/PPSA83150`, and `build/runtime-mm3d/product/TriAevum.pie` is the file for reading crash addresses.

## Setup for Windows
On Windows, with Python, PyQt6 and PyInstaller: `setup\build-windows.cmd PYTHON.exe`. It runs the tests, builds the program and checks it.

## Other scripts
| Script | Use |
|---|---|
| `scripts/package.py` | Makes the app folder. Raise `contentVersion` there for every release. |
| `scripts/read-report.py` | Reads a player's problem report |
| `scripts/symbolize.py` | Turns crash addresses into function names |

`ps5-changes.patch` holds every change to TriAevum's existing files; new files are not in it.
