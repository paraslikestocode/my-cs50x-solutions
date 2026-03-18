amount_due = 50
print(f"Amount Due: {amount_due}")
while True:
    coin = int(input("Insert Coin: "))

    if coin not in [5, 10, 25]:
        print(f"Amount Due: {amount_due}")
        continue

    elif coin in [5, 10, 25]:
                amount_due = amount_due - coin

                if amount_due> 0 :
                      print(f"Amount Due: {amount_due}")

                if amount_due == 0:
                    print("Change Owed: 0")
                    break

                elif amount_due < 0 or coin > amount_due:
                    change_owed = abs(amount_due)
                    print(f"Change Owed: {change_owed}")
                    break






