# -*- coding: utf-8 -*-
"""Lays every line quoted in a <pre> block of the lessons beside the pinned source.

Usage: python tools/check_quotes.py <path to a local checkout of grh-lean at the pinned commit>/grh-compact
A quoted line counts as verbatim if it occurs in a file of the edition after collapsing whitespace.
Lines that are shell commands, or that end in an ellipsis to mark an omission, are listed as 'not a quotation'.
Exit code 1 if a line is neither verbatim nor one of those. Nothing is compiled.
"""
import glob, html, io, os, re, sys

base = sys.argv[1].rstrip("/\\") + "/"
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
parts = []
for d, _, fs in os.walk(base):
    for f in fs:
        if f.endswith((".lean", ".md", ".json", ".toml")) or f == "lean-toolchain":
            parts.append(re.sub(r"\s+", " ", io.open(os.path.join(d, f), encoding="utf-8").read()))
corpus = " \n ".join(parts)
total, bad, other = 0, [], []
for f in sorted(glob.glob(os.path.join(here, "l*.html")) + glob.glob(os.path.join(here, "p*-*.html"))):
    t = io.open(f, encoding="utf-8").read()
    for pre in re.findall(r"<pre>(.*?)</pre>", t, re.S):
        for line in html.unescape(re.sub(r"<[^>]+>", "", pre)).split("\n"):
            s = re.sub(r"\s+", " ", line).strip()
            if not s:
                continue
            total += 1
            if s in corpus:
                continue
            if s.endswith("…") or re.match(r"(git|cd|grep|lake) ", s):
                other.append((os.path.basename(f), s))
            else:
                bad.append((os.path.basename(f), s))
out = ["quoted lines: %d, verbatim: %d, not a quotation: %d, deviating: %d" % (total, total - len(bad) - len(other), len(other), len(bad))]
out += ["  DEVIATES %s: %s" % b for b in bad]
sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
sys.exit(1 if bad else 0)
