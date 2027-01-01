device = input("Device name: ")
total = int(input("Total ports: "))
used = int(input("Used ports: "))
free = total - used
print(f"{device} has {free} free ports")


if free == 0:
    print("full")
elif free < 0:
    print ("invalid input")
elif free <= 6:
    print("almost full")
else:
    print("Available")
