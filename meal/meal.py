

def main():
    time = input("What time is it?: ")
    z = convert(time)


    if 7.0 <= z <= 8.0:
        print("breakfast time")

    elif 12.0 <= z <= 13.0:
        print("lunch time")

    elif 18.0 <= z <= 19.0:
        print("dinner time")

def convert(time):
    hour, minute =  time.split(":")
    hour = float(hour)
    minute = float(minute)/60
    return hour + minute




if __name__ == "__main__":
    main()
