"""Remove the language pie chart from the generated 3D contribution SVG.

usage: trim_3d.py IN OUT [--compact]   (--compact also drops the star/fork counts and moves the total left)
"""
import sys
import xml.etree.ElementTree as ET
NS = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", "http://www.w3.org/2000/svg")
src, dst = sys.argv[1:3]
tree = ET.parse(src)
root = tree.getroot()
pie = [g for g in root.findall(NS + "g") if g.get("transform") == "translate(40, 520)"]
if len(pie) != 1:
    sys.exit("pie chart not found: the SVG layout may have changed")
root.remove(pie[0])
if "--compact" in sys.argv:
    foot = root.findall(NS + "g")[-1]
    items = list(foot)
    total, label, date = items[0], items[1], items[-1]
    for e in items[2:-1]:
        foot.remove(e)
    total.set("x", "60"); total.set("y", "770"); total.set("text-anchor", "start")
    total.set("style", "font-size: 64px; font-weight: bold;")
    label.set("x", "62"); label.set("y", "808")
tree.write(dst, encoding="unicode")
