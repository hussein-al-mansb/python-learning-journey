devices = [
    {"name": "R1", "total": 24, "used": 18},
    {"name": "SW1", "total": 48, "used": 48},
    {"name": "SW2", "total": 24, "used": 10}
]

def free_ports (total , used):
    free = total - used
    return free

for x in devices:
    free = free_ports(x["total"] , x["used"])
    if free == 0:
        print(f"{x['name']}: full")
    else:
        print(f"{x['name']}: {free} free ports")
