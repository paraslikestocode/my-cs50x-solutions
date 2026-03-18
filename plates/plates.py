def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):


            for i in range(len(s)):

              if s[i].isdigit():
                   if s[i:].startswith("0"):
                        print(i)
                        return False
                   if not s[i:].isdigit():
                        return False

            return s[0:2].isalpha() and 2 <= len(s)<= 6 and (s[2:].isalpha() or s[2:].isdigit() or s.isalnum())




main()

