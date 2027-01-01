# using file


file = open(r"D:servers.text", "w")
file.write("DC01 is online")
file.close()
file = open(r"D:servers.text", "a")
file.write("\n DB01 is offline")
file.close()
file = open(r"D:servers.text", "r")
read = file.read()
print (read)
file.close()

file = open(r"D:servers.text" ,"r")
line = file.readlines()
print(line)
file.close()

with open(r"D:servers.text" , "r") as file:

    print(file.read())

with open(r"D:servers.text" , "a") as file:
    file.write("\n FW01 is online")

with open(r"D:servers.text", "r") as file:
    s = file.read()
    print(s)
