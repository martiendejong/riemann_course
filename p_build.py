# -*- coding: utf-8 -*-
"""Build only one prerequisite block, without running the whole site build:  python p_build.py blockp2
Executes the helper part of build_lessons.py (N, P, subject, quiz, page), calls <module>.build(...) and writes its lessons
(p*-*.html) into this folder. Does not touch the index or any other lesson."""
import importlib
import io
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
sys.path.insert(0, here)
src = io.open("build_lessons.py", encoding="utf-8").read()
ns = {"__name__": "helpers"}
exec(compile(src[:src.index("import block2,")], "build_lessons_helpers", "exec"), ns)
mod = importlib.import_module(sys.argv[1])
out = mod.build(ns["N"], ns["P"], ns["subject"], ns["quiz"], ns["page"], ns["PIN"], ns["GH"], ns["RR"])
for k, v in out.items():
    with io.open(k + ".html", "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
print("written:", ", ".join(sorted(out)))
