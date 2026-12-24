import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "museum.txt")

artifact = {
    "inventory_id": "INV001",
    "title": "Mona Lisa",
    "creator": "Leonardo da Vinci",
    "period": "Renaissance",
    "category": "Peinture",
    "estimated_value": 850000000,
}

artifacts = []

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line != "":
                p = line.split("|")
                value = float(p[5])
                if value.is_integer():
                    value = int(value)
                artifacts.append({
                    "inventory_id": p[0],
                    "title": p[1],
                    "creator": p[2],
                    "period": p[3],
                    "category": p[4],
                    "estimated_value": value,
                })
