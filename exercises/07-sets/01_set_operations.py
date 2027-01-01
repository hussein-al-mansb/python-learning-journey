# using Set
ips = {
"192.168.1.1",
"192.168.1.2",
"192.168.1.1",
"192.168.1.3"}

print(ips)
print(len(ips))

for ip in ips:
    print(ip)

ips.add("10.10.10.10")

print(ips)

for ip in ips:
    print(ip)

ips.remove("192.168.1.1")
print(ips)

for ip in ips:
    print(ip)

ips.discard("3.3.3.3")
