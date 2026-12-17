"""Rebuild index.html: inject the plate images (src/plates.json) into src/template.html."""
from pathlib import Path
here = Path(__file__).parent
html = (here / "template.html").read_text().replace("/*PLATES*/", (here / "plates.json").read_text())
(here.parent / "index.html").write_text(html)
print("wrote index.html")
