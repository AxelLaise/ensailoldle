import json
from champions import Champion


def load_data():
    champions = {}

    with open("champions.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for champ in data:
        champion = Champion(
            name=champ["name"],
            title=champ["title"],
            genre=champ["genre"].split(","),
            gender=champ["gender"],
            ressource=champ["resource"],
            skincount=champ["skinCount"],
            release=champ["releaseDate"],
            region=champ["region"].split(","),
            lane=champ["lane"].split(","),
            attacktype=champ["attackType"]
        )

        champions[champion.name] = champion

    output = {
        name: champ.to_dict()
        for name, champ in champions.items()
    }

    with open("champions_final.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)



def load_champions(path="data/champions_final.json"):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    champions = {}
    for name, info in data.items():
        champions[name] = Champion(
            name=name,
            title=info["title"],
            genre=info["genre"],
            gender=info["gender"],
            ressource=info["resource"],
            skincount=info["skinCount"],
            release=info["releaseDate"],
            region=info["region"],
            lane=info["lane"],
            attacktype=info["attackType"],
        )
    return champions
