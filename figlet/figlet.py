import sys
import random
from pyfiglet import Figlet

figlet = Figlet()


list = figlet.getFonts()


if len(sys.argv) == 1:
        s = input("")
        f = random.choice(list)
        figlet.setFont(font=f)
        print(figlet.renderText(s))


elif len(sys.argv) == 3 and (sys.argv[1] == "-f" or sys.argv[1] == "--font") and (sys.argv[2] in list):
            s = input("")
            f = sys.argv[2]
            figlet.setFont(font=f)
            print(figlet.renderText(s))

else:
        sys.exit("Invalid usage")





