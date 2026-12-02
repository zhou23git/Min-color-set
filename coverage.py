"""Code-based coverage grid. Inferred code scheme (not documented by Ohuhu, checked against swatches):
family letters + 1st digit = saturation group (0 vivid .. 9 muted) + remaining digits = value (0 light .. 16 dark)."""
import json, re, sys
S = {k:set(v["colors"]) for k,v in json.load(open("sets.json")).items() if not k.startswith("_")}
GREYS = {"CG","BGY","WG","GG","YGY"}
HUES = ["Y","YR","E","R","RV","V","BV","B","BG","G","YG"]
def parse(c):
    if c=="120": return ("K",0,16)
    f,d = re.match(r"([A-Z]+)(\d+)",c).groups()
    return (f,int(d[0]),int(d[1:]) if len(d)>1 else 0)
def vband(v, grey=False):
    # greys use a 0-9 scale (WG10 pale, BGY38 near-black); hues run to ~16
    if grey: return "L" if v<=3 else ("M" if v<=6 else "D")
    return "L" if v<=4 else ("M" if v<=9 else "D")
def sband(s): return "viv" if s<=1 else ("mod" if s<=4 else "mut")
combos = {"Skin+168":["Skin 36","Basic 168"],"Skin+104":["Skin 36","Basic 104"],"Skin+72":["Skin 36","Basic 72"]}
print("Cells = light/mid/dark value bands; number = how many markers in that cell\n")
print("family".ljust(7)+"".join(n.center(16) for n in combos))
for f in HUES+["greys","K","FY"]:
    row=f.ljust(7)
    for n,ks in combos.items():
        cs=[parse(c) for k in ks for c in S[k]]
        sel=[p for p in set(cs) if (p[0] in GREYS if f=="greys" else p[0]==f)]
        cnt={b:sum(1 for p in sel if vband(p[2],p[0] in GREYS)==b) for b in "LMD"}
        row+=(" ".join(f"{b}{cnt[b]:<2}" for b in "LMD")).center(16)
    print(row)
print("\nSaturation spread per chromatic family (vivid/moderate/muted):")
for n,ks in combos.items():
    cs={parse(c) for k in ks for c in S[k]}
    gaps=[]
    for f in HUES:
        sel=[p for p in cs if p[0]==f]
        for b in "LMD":
            if not any(vband(p[2])==b for p in sel): gaps.append(f"{f}-{b}")
    tot={s:sum(1 for p in cs if p[0] in HUES and sband(p[1])==s) for s in ("viv","mod","mut")}
    print(f"  {n:9s} {tot}  empty hue/value cells: {gaps or 'none'}")
