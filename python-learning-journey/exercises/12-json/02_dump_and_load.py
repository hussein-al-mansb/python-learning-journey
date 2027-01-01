import json
D = {

    "name" : "SW01",
    "ports" : "48",
    "status": "online"
}

with open(r"D:\dawnloads\ switch.json", "w") as file:
    json.dump(D, file)

with open(r"D:\dawnloads\ switch.json", "r") as file:
    data = json.load(file)
    print(data)
    print(data["name"])
