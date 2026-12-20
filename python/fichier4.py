import json
niveaux= {"python":3, "html":4, "sql":4 }
with open ("niveaux.json", "w") as f:
    json.dump(niveaux, f)