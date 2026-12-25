# Next Monday Finale: writes the one judged line to /output/entry.txt.
import os
LINE = "Two stars: 2026 had a gripping subplot about a leaking tap, 47 tabs of self-improvement, and a hero who kept saying 'next Monday' like it was a season finale."
assert 1 <= len(LINE) <= 200
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
