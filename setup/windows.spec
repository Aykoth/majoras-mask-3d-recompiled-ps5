# PyInstaller recipe of the Windows program: one file, no console.
a = Analysis(["gui.py"], pathex=["."], datas=[("icon.png", ".")], hiddenimports=["core", "download"], excludes=["tkinter"])
exe = EXE(PYZ(a.pure), a.scripts, a.binaries, a.datas, [], name="Majoras-Mask-3D-Recompiled-PS5-Setup-v0.9.0", icon="icon.ico", console=False, upx=False)
