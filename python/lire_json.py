import json
with open ("niveaux.json", "r") as f:
    données= json.load(f)

print(données)
print(données["html"])