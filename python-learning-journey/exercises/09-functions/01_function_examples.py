# using Functions

def calculate_cost(x , y):
    free = x * y
    return free


def check_server():
    print("checking server...")
    print("server is running")


def check_device(x):
    print(f"{x} is running ")
    print(f"{x} is online")
    print(f"{x} is online")

def server_info(name, ip, ram):
    print(f"{name} - {ip} - {ram}")

def calculate_salary(salary , bonus=500):
    all = salary + bonus
    return all

check_server()
check_server()
check_server()

check_device("R1")
check_device("SW1")
check_device("FW1")

server_info("DC01", "192.168.1.10 ", "16 GB")
server_info("WEB01", "192.168.1.20 ", "32 GB")

total = calculate_cost(500 , 4)
print(total)

saliry= calculate_salary(5000)
saliry1= calculate_salary(5000 , 1000)

print(saliry)
print(saliry1)
