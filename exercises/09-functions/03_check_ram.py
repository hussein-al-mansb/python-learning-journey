servers = [
    {"name": "DC01", "ram": 16},
    {"name": "WEB01", "ram": 32},
    {"name": "DB01", "ram": 64}
]

def check_ram(ram):
    if ram >= 32:
        state = "enough"
        return state
    else:
        state = "low"

        return state

for x in servers:
    check = check_ram(x["ram"])
    print(check)
