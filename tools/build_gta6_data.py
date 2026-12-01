"""Merge research JSON files into gta6/data.js (window.GTA6)."""
import json, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
data = {"updated": sys.argv[3] if len(sys.argv) > 3 else ""}
for name in ["missions", "cheats", "tips", "world", "social", "missables"]:
    data[name] = json.loads((src / f"{name}.json").read_text())
side = {"strands": [], "sources": []}
for n in ["side_a", "side_b"]:
    f = src / f"{n}.json"
    if f.exists():
        d = json.loads(f.read_text()); side["strands"] += d.get("strands", []); side["sources"] += d.get("sources", [])
data["side"] = side
out.write_text("window.GTA6 = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
print("wrote", out, out.stat().st_size, "bytes")
