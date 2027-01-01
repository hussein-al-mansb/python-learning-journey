while True:

    try:
        enter = int(input("enter number of ports: "))

    except ValueError:
        print("invalid number, try again")

    else:
        print(f"total ports {enter}")
        print("operation successful")

        break
