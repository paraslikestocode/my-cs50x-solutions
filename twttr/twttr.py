txt = input("Input: ")
for i in ["a", "i", "e" ,"o" ,"u", "A", "I", "E" ,"O" ,"U"]:
    if i in txt:
        txt = txt.replace(i, "")

print(f"Output: {txt}")
