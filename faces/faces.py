def main():
    text = input("Enter your text: ")
    print(convert(text))

def convert(emoji):
    x = emoji.replace(":)","🙂").replace(":(","🙁")
    return x

main()

