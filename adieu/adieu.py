import sys
import inflect
p = inflect.engine()

l = []

while True:
    try:
        name = input("Enter: ")
        l.append(name)
    except EOFError:
        print(f"Adieu, adieu, to {p.join(l)}")
        break


