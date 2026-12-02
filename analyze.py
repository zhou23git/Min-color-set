import json, itertools, re
S = {k:v for k,v in json.load(open("sets.json")).items() if not k.startswith("_")}
# Bundles derived from Ohuhu's nesting chart (verified: 120+104+Mid+Sweetness = exactly 320 distinct codes)
c=lambda *ks: sorted(set().union(*[S[k]["colors"] for k in ks]))
S["Basic 168"]={"price":149.99,"colors":c("Basic 120","Pastel 48 (Sweetness)")}
S["Basic 216"]={"price":199.99,"colors":c("Basic 120","Pastel 48 (Sweetness)","Mid-tone 48")}
S["Pastel 96"]={"price":94.99,"colors":c("Pastel 48 (Sweetness)","Pastel 48 (Blossoming)")}
for k,v in S.items():
    c=v["colors"]; assert len(c)==len(set(c)), k
    print(f"{k:24s} n={len(c):3d} ${v['price']}")
print("\nOverlap with Skin 36:")
sk=set(S["Skin 36"]["colors"])
for k,v in S.items():
    if k!="Skin 36": print(f"  {k:24s} {sorted(sk&set(v['colors']))}")
others=[k for k in S if k!="Skin 36"]
rows=[]
for r in range(0,5):
    for combo in itertools.combinations(others,r):
        u=set(sk); p=S["Skin 36"]["price"]; tot=36
        for k in combo: u|=set(S[k]["colors"]); p+=S[k]["price"]; tot+=len(S[k]["colors"])
        rows.append((len(u),p,tot-len(u),("Skin 36",)+combo))
rows.sort(key=lambda r:(-r[0],r[1]))
# Pareto frontier: most unique for price
print("\nPareto-optimal combos (no cheaper combo has >= as many unique colors):")
best=-1
for n,p,dup,c in sorted(rows,key=lambda r:(r[1],-r[0])):
    if n>best:
        best=n; print(f"  ${p:7.2f}  unique={n:3d}  dupes={dup:2d}  $/new={p/n:.2f}  {' + '.join(c)}")
print("\nAll combos with Skin 36, by unique count:")
for n,p,dup,c in rows: print(f"  {n:3d} unique  ${p:7.2f}  dupes={dup:2d}  {' + '.join(c)}")
