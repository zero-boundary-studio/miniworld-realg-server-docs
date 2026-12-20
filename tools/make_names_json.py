import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "gamem_methods.json"), encoding="utf-8"))
out = {mod: [m["name"] for m in ms] for mod, ms in d.items()}
json.dump(out, open(os.path.join(HERE, "gamem_names.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(sum(len(v) for v in out.values()))
