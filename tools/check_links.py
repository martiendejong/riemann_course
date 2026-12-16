# -*- coding: utf-8 -*-
"""Checks every link from the lessons into the pinned Lean source, and every internal link.

Usage: python tools/check_links.py <path to a local checkout of grh-lean at the pinned commit>/grh-compact
For each source link: the file must exist in the checkout and a line anchor must lie inside the file.
Exit code 1 if anything is wrong. Nothing is downloaded and nothing is compiled.
"""
import glob, io, os, re, sys

PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
base = sys.argv[1].rstrip("/\\") + "/"
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
link = re.compile(r'href="https://github\.com/lsernau/grh-lean/blob/' + PIN + r'/grh-compact/([^"#]*)(?:#L(\d+)(?:-L(\d+))?)?"')
bad, n = [], 0
for f in sorted(glob.glob(os.path.join(here, "*.html"))):
    t = io.open(f, encoding="utf-8").read()
    name = os.path.basename(f)
    for m in link.finditer(t):
        n += 1
        p = base + m.group(1)
        if not os.path.exists(p):
            bad.append((name, m.group(1), "missing in the pinned source"))
        elif m.group(2) and os.path.isfile(p):
            length = sum(1 for _ in io.open(p, encoding="utf-8"))
            hi = int(m.group(3) or m.group(2))
            if hi > length:
                bad.append((name, m.group(1), "line %d beyond the end (%d lines)" % (hi, length)))
    for m in re.finditer(r'href="([\w\-]+\.html)(?:#\w+)?"', t):
        if not os.path.exists(os.path.join(here, m.group(1))):
            bad.append((name, m.group(1), "internal link to a missing page"))
    if "grh-lean/blob/" in t and len(re.findall(r"grh-lean/blob/(?!" + PIN + ")", t)):
        bad.append((name, "", "a source link that is not pinned"))
print("source links checked: %d, problems: %d" % (n, len(bad)))
for b in bad:
    print("  %s: %s (%s)" % b)
sys.exit(1 if bad else 0)
