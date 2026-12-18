"""Construit dist/index.html (page autonome servie sur atlas.benross.ch)
à partir de src/atlas.html (source au format artifact claude.ai).
Usage : python3 build.py"""
import re, pathlib

here = pathlib.Path(__file__).parent
src = (here / "src/atlas.html").read_text()
n = re.search(r'id="n">(\d+)<', src).group(1)

head = (
    '<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    f'<meta name="description" content="{n} styles de design web avec démo HTML live, palette, polices et mots-clés.">\n'
)
out = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "", 1)
out = out.replace("body{background:var(--bg);", "body{margin:0;background:var(--bg);", 1)
out = out.replace("</style>\n\n", "</style>\n\n</head>\n<body>\n", 1)
out = head + out.rstrip("\n") + "\n\n</body>\n</html>\n"

(here / "dist").mkdir(exist_ok=True)
(here / "dist/index.html").write_text(out)
print(f"dist/index.html : {n} styles, {len(out) // 1024} Ko")
