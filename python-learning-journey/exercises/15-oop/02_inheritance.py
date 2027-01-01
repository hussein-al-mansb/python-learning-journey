class server:
    def __init__(self, name, ram, ip):
        self.name = name
        self.ram = ram
        self.ip =ip
    def check_ram(self):
        if self.ram >= 32:
            print("Enough ram")

        else:
            print("low ram")

class Device(server):
    def __init__(self, name, ram, ip, size):
        super().__init__(name, ram, ip)
        self.size = size


DC01 = server("DC01", 16, "192.168.1.10" )
WEB01 = server("WEB01", 32, "192.168.1.20")
Laptop01 = Device("laptop", 50, "192.168.2.20", "large")

print(DC01.name)
print(DC01.ram)
print(DC01.ip)

print(WEB01.name)
print(WEB01.ram)
print(WEB01.ip)

DC01.check_ram()
WEB01.check_ram()

print (Laptop01.name)
print (Laptop01.ram)
print (Laptop01.ip)
print (Laptop01.size)
