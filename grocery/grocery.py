d = {}
ctr = 0
while True:

    try:
        item = input("")
        if item not in d:
            ctr = 1
            d[item] = ctr
        elif item in d:
            ctr += 1
            d[item] = ctr


    except EOFError:
        break

for item in sorted(d):
    print(f"{d[item]} {item.upper()}")
