servers = [
    {"name": "DC01", "ram": 16},
    {"name": "WEB01", "ram": 32},
    {"name": "DB01", "ram": 64},
    {"name": "FILE01", "ram": 8}
]

ser = {x["name"]: x["ram"] for x in servers if x["ram"] >= 32}
print(ser)
