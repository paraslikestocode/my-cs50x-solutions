x = input("Enter the answer to the great question of life: ").lower().strip()
match x:
    case "42" | "forty-two" | "forty two" :
        print("Yes")
    case _:
        print("No")
