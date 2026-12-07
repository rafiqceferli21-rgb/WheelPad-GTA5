# PyInstaller spec: pyinstaller WheelPad.spec
# Keeps only what WheelPad needs (SDL2 joystick + vgamepad) so the exe stays small.
from PyInstaller.utils.hooks import collect_all

datas, binaries, hiddenimports = collect_all("vgamepad")

DROP_DLLS = (
    "sdl2_ttf", "freetype", "libwebp", "libtiff", "libopus", "sdl2_mixer",
    "libmodplug", "libjpeg", "libpng", "sdl2_image", "zlib1", "portmidi", "libogg",
)
DROP_MODULES = [
    "tkinter", "unittest", "pydoc", "doctest", "email", "http", "xml", "xmlrpc",
    "sqlite3", "asyncio", "multiprocessing", "numpy", "lib2to3", "distutils",
    "pygame.examples", "pygame.tests", "pygame.docs", "pygame.freetype",
    "pygame.font", "pygame.mixer", "pygame.mixer_music", "pygame.image",
    "pygame.imageext", "pygame.sndarray", "pygame.surfarray", "pygame.midi",
    "pygame.camera", "pygame.pkgdata", "pygame.ftfont", "pygame.sysfont",
]

a = Analysis(
    ["g29_gta.py"],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    excludes=DROP_MODULES,
)
a.binaries = [b for b in a.binaries if not any(d in b[0].lower() for d in DROP_DLLS)]
# vgamepad ships the ViGEmBus installers; users install the driver themselves.
a.datas = [d for d in a.datas if not d[0].lower().endswith((".msi", ".exe"))]

pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, a.binaries, a.datas, [],
    name="WheelPad",
    console=True,
    upx=False,
)
