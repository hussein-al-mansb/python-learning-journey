import os

ask = (input("enter the name of the folder you want to make: "))
path = os.path.join(r"D:\dawnloads", ask)
ex = os.path.exists(path)
if ex:
    print("folder exists")
else:
    os.makedirs(path)
    print("folder created successfully")
