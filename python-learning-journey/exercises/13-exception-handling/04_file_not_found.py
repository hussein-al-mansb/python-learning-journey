try:
    name = (input("enter the file name: "))
    with open (rf"D:\dawnloads\{name}", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("file not found")
