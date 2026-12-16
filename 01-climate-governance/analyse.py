from pathlib import Path
import csv
from math import isclose

root = Path(__file__).resolve().parents[1]
with (root / "data/ghana-ndc.csv").open(encoding="utf8") as f:
    rows = {r["category"]: r for r in csv.DictReader(f)}
u,c,t,r = [float(rows[k]["reduction_mtco2e"]) for k in ("unconditional","conditional","target","reported")]
nu,nc,nt = [int(rows[k]["measures"]) for k in ("unconditional","conditional","target")]
assert nu+nc == nt and isclose(u+c,t)
a,b = 100*nc/nt,100*c/t
print(f"Conditional shares: {a:.1f}% of measures, {b:.1f}% of reductions")
print(f"Difference: {a-b:.1f} percentage points. Reported progress: {100*r/t:.1f}%")
print("Conditional delivery | Total Mt | Gap Mt")
for f in (0,.5,.75,1):
    print(f"{f:20.0%} | {u+c*f:8.2f} | {t-u-c*f:6.2f}")
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="290" viewBox="0 0 860 290"><rect width="860" height="290" fill="#f4f8fa"/><g font-family="sans-serif" fill="#17334b"><text x="32" y="44" font-size="25" font-weight="bold">Ghana • Conditional share of the 2030 mitigation plan</text>']
for y,label,v in [(85,"Measures",a),(161,"Planned reductions",b)]:
    svg.append(f'<text x="32" y="{y+23}" font-size="19">{label}</text><rect x="240" y="{y}" width="480" height="32" fill="#d5e2e8"/><rect x="240" y="{y}" width="{4.8*v}" height="32" fill="#00776e"/><text x="742" y="{y+23}" font-size="21" font-weight="bold">{v:.1f}%</text>')
svg.append('<text x="32" y="254" font-size="16">Source: Ghana’s 2021 updated NDC. Each full bar represents 100% of its category.</text></g></svg>')
(root/"figures").mkdir(exist_ok=True)
(root/"figures/conditional.svg").write_text("".join(svg),encoding="utf8")
