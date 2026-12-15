# -*- coding: utf-8 -*-
"""How much of the compact Lean edition do the lessons cite?  Text-level measure, nothing compiled.

Usage: python tools/coverage.py <dir with modules.json and decls.json from the static analysis>
Counts (a) source files linked from a lesson, (b) declarations named in a lesson inside <code>.
Citing a file or naming a declaration is not the same as explaining its proof.
"""
import glob, io, json, os, re, sys, collections

A = sys.argv[1].rstrip("/\\") + "/"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pf = json.load(io.open(A + "modules.json", encoding="utf-8"))["per_file"]
D = json.load(io.open(A + "decls.json", encoding="utf-8"))
total = sum(f["code"] for f in pf.values())
html = "".join(io.open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(HERE, "l*.html")))
links = {l for l in re.findall(r"grh-compact/src/([\w/.\-]+?\.lean)", html) if l in pf}
names = collections.defaultdict(list)
for d in D:
    if d["name"]:
        names[d["name"]].append(d)
        names[d["name"].split(".")[-1]].append(d)
hit = {}
for c in set(re.findall(r"<code>([^<]{3,80})</code>", html)):
    c = c.strip()
    for key in (c, c.replace("New.", "", 1)):
        if key in names and len(key) > 5:
            d = names[key][0]
            hit[(d["file"], d["line"])] = d
folders = collections.Counter("/".join(k.split("/")[:2]) for k in pf if "/" in k)
touched = {"/".join(l.split("/")[:2]) for l in links if "/" in l}
fl = sum(pf[l]["code"] for l in links)
dl = sum(d["code_lines"] for d in hit.values())
print("files linked: %d of %d (%.1f%%); code lines in them: %d of %d (%.1f%%)" % (len(links), len(pf), 100.0 * len(links) / len(pf), fl, total, 100.0 * fl / total))
print("declarations named: %d of %d (%.2f%%); their code lines: %d (%.2f%%)" % (len(hit), len(D), 100.0 * len(hit) / len(D), dl, 100.0 * dl / total))
print("folders touched: %d of %d; never linked: %s" % (len(touched), len(folders), ", ".join(sorted(set(folders) - touched))))
