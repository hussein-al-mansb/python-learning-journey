# using Dictionaries:
server = {
    "name" : "DC01",
    "ip"   : "192.168.1.10",
    "os"   : "Windows Server"
}

print(server["name"])
print(server["ip"])
print(server["os"])

server["location"] = "Jeddah"

server["cost"] = "399"
server["ip"] = "10.10.10.10"

print (server["location"])
print(server["cost"])

del server["os"]

print(server)
print(server.get("ip"))
print(server.get("ram"))

print(server.keys())

print(server.values())

print (server.items())

server.update({
    "location" : "riyadh",
    "cost" : 750,
    "ram" : 32,

})

print(server)

removed_ram = server.pop("ram")

print(removed_ram)
print(server)

for key, value in server.items():
    print(f"{key} : {value}")
