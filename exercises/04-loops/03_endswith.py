devices = ["router1", "switch1", "router2", "firewall1", "server1"]
for e in devices:
    if not e.endswith("1"):
        print (e)
