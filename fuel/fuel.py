

while True:
    try:
        fraction = input("Fraction: ")
        x,y = fraction.split("/")
        percent = int(x)/int(y)*100

        if int(x) > int(y):
            continue

        elif percent <= 1:
            print("E")
            break

        elif 100 >= percent >= 99:
            print("F")
            break

        else:
            print(f"{round(percent)}%")
            break

    except ValueError:
        pass

    except ZeroDivisionError:
        pass

