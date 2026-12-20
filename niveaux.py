import json

niveaux= {"python": 2, "java": 3, "c++":3}

with open ("niveaux.json", "w", encoding="utf-8") as f:
    json.dump (niveaux, f, indent=2, ensure_ascii=False)


