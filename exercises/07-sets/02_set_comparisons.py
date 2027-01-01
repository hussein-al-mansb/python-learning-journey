network1 = {"192.168.1.1", "192.168.1.2"}
network2 = {"192.168.1.2", "192.168.1.3"}

commen = network1.intersection(network2)
print (commen)

uni = network1.union(network2)
print(uni)

diff = network1.difference(network2)
print(diff)
