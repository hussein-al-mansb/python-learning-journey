# Create a list of network devices
devices = ["pc1", "pc2"]
print (devices)
devices.append("pc3")
devices.append("pc4")
devices.extend(["pc5","pc6"])
print(len(devices))
print (devices)
devices.remove("pc1")
print(len(devices))
print(devices)
