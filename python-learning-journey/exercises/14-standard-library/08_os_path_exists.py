import os
enter = (input("enter the name of the file you're looking for: "))
path = (r"D:\dawnloads")
jo = os.path.join(path , enter)
file = os.path.exists(jo)

if file == True:
    print("file exists")

else:
    print("file not found")
