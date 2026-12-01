"""Merge research JSON files into gta6/data.js (window.GTA6)."""
import json, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
data = {"updated": sys.argv[3] if len(sys.argv) > 3 else ""}
for name in ["missions", "cheats", "tips", "world", "social", "missables"]:
    data[name] = json.loads((src / f"{name}.json").read_text())
out.write_text("window.GTA6 = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
print("wrote", out, out.stat().st_size, "bytes")
