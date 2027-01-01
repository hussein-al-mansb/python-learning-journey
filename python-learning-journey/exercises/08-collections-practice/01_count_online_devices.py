devices = [
    {"name": "R1", "status": "Online"},
    {"name": "SW1", "status": "Offline"},
    {"name": "FW1", "status": "Online"}
]
count = 0
for R in devices:
    if R["status"] == "Online":
        print( R["name"])
        count +=1

print(count)
