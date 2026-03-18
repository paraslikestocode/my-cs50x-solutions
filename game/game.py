import random

while True:
    try:
        n = int(input("Level: "))
        num = random.randint(1,n)
        break
    except ValueError:
          continue




while True:
        try:
            guess = int(input("Guess: "))

            if guess > num:
                print("Too large!")




            elif guess < num:
                print("Too small!")
                



            elif guess == num:
                print("Just right!")
                break


        except ValueError:
             continue


