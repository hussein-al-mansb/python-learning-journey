try:
    res = int(input("enter the number of devices: "))
    print(5000/res)
except ZeroDivisionError:
    print("cannot divide by zero")

except ValueError:
    print("invalid number")
