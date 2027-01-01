device = {
    "name": "SW01",
    "ports": 48,
    "status": "Online"
}
try:
    ent = str(input("enter the key: "))
    print(device[ent])
except KeyError:
    print("wrong key")
