variable = input("camelCase: ")
for char in variable:
    if char.isupper():
        variable = variable.replace(char, f"_{char.lower()}")
print(f"snake_case: {variable}")
