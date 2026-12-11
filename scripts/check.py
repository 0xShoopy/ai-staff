"""Validates every staff brief. Standard library only."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "data" / "staff.json").read_text())
errors = []
for s in data:
    p = root / "staff" / f"{s['id']:02d}-{s['slug']}" / "prompt.txt"
    if not p.exists():
        errors.append(f"missing {p}"); continue
    text = p.read_text()
    for line in ("Name:", "Job:", "Description:", "Never:"):
        if line not in text:
            errors.append(f"{p}: no {line} line")
    if text.strip() != s["prompt"].strip():
        errors.append(f"{p}: differs from data/staff.json")
print("\n".join(errors) or f"ok: {len(data)} briefs")
sys.exit(1 if errors else 0)
