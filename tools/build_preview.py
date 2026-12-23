"""Writes preview.html, which draws watchface.xml in a browser. Run: python3 tools/build_preview.py"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).parent.parent
RES = ROOT / "watchface/src/main/res"


def b64(name):
    return base64.b64encode((RES / name).read_bytes()).decode()


html = (ROOT / "tools/preview_template.html").read_text()
for key, value in {
    "@@BOLD@@": b64("font/antonio_bold.ttf"),
    "@@REG@@": b64("font/antonio_regular.ttf"),
    "@@BELL@@": b64("drawable/bell.png"),
    "@@XML@@": b64("raw/watchface.xml"),
    "@@CAP@@": "0.859375",  # cap height of the font, in ems
}.items():
    html = html.replace(key, value)
(ROOT / "preview.html").write_text(html)
