months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

while True:
    try:
        date = input("Date: ").strip()

        if any(date.startswith(month) for month in months):
            month_day, year = date.split(",")
            month_str, day = month_day.strip().split(" ")
            month = months.index(month_str) + 1
            day = int(day)
            year = year.strip()
            if 1 <= day <= 31:
                print(f"{year}-{month:02}-{day:02}")
                break

        elif "/" in date:
            month, day, year = date.split("/")
            month = int(month)
            day = int(day)
            if 1 <= day <= 31 and 1 <= month <= 12:
                print(f"{year}-{month:02}-{day:02}")
                break

    except (ValueError, IndexError):
        continue
