"""Merge research JSON files into gta6/data.js (window.GTA6)."""
import json, re, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
data = {"updated": sys.argv[3] if len(sys.argv) > 3 else ""}
for name in ["missions", "cheats", "tips", "world", "social", "missables"]:
    data[name] = json.loads((src / f"{name}.json").read_text())
side = {"strands": [], "sources": []}
for n in ["side_a", "side_b"]:
    f = src / f"{n}.json"
    if f.exists():
        d = json.loads(f.read_text()); side["strands"] += d.get("strands", []); side["sources"] += d.get("sources", [])
# merge strands that share a giver; keep the richer version of each mission
merged = {}
for st in side["strands"]:
    key = st.get("giver", "").split("(")[0].strip().split(" ")[0].lower()
    if key not in merged:
        merged[key] = st; continue
    base = merged[key]
    norm = lambda n: re.split(r"[（(]", n)[0].strip().lower()
    byname = {norm(m["name"]): m for m in base.get("missions", [])}
    for m in st.get("missions", []):
        cur = byname.get(norm(m["name"]))
        if cur is None:
            base["missions"].append(m)
        elif len(m.get("steps_ja", [])) > len(cur.get("steps_ja", [])):
            keep = cur["name"]; cur.update(m); cur["name"] = keep
    for f2 in ["start_ja", "missable_ja", "strand_reward_ja", "note_ja"]:
        if not base.get(f2) and st.get(f2):
            base[f2] = st[f2]
side["strands"] = [s for s in merged.values() if any(m.get("steps_ja") for m in s.get("missions", []))]
seen = set(); side["sources"] = [s for s in side["sources"] if not (s["url"] in seen or seen.add(s["url"]))]
data["side"] = side
cf = src / "codes.json"
if cf.exists():
    data["codes"] = json.loads(cf.read_text())
out.write_text("window.GTA6 = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
print("wrote", out, out.stat().st_size, "bytes")
