while True:
    try:
        sam = int(input("enter a number: "))
        print(100/sam)
    except ZeroDivisionError:
        print("enter a number other than zero, try again")
    except ValueError:
        print("enter a number, try again")

    else:
        print("success")

        break
    finally:
        print("operation finished")
