import time
import webbrowser

links = {
    "1": "https://itsvijaysingh.github.io/Snow-Rider3D/",
    "2": "https://g8hh.github.io/cookieclicker/",
    "3": "https://duckduckgo.com/",
    "4": "https://2v2.io/",
    "5": "https://fnaf1.io/",
    "6": "https://classicjoy.games/games/super-mario-bros",
    "7": "https://classicjoy.games/games/super-mario-64",
    "8": "https://www.retrogames.cz/play_414-DOS.php"
}

# Print menu once
print("\nALL UNBLOCKED SITES IN SCHOOL:")
time.sleep(0.1)
print("\nHELP:")
time.sleep(0.1)
print("FOR HOW TO BYPASS BLOCK SITES TYPE 0")
time.sleep(0.1)
print("\nUNBLOCKED SITES:")
time.sleep(0.1)
print("for Snow Rider 3D type 1")
print("for Cookie Clicker type 2")
print("for DuckDuckGo type 3")
print("for 2v2.io type 4")
print("for FNAF 1 type 5")
print("for Super Mario Bros type 6")
print("for Super Mario 64 type 7")
print("for DOOM type 8")
print("\nfor ALL type 9")
print("to QUIT type q\n")

# Loop for input
while True:
    ask = input("Which one do you want to access: ")

    if ask == "q":
        print("\nGoodbye!")
        break
    elif ask == "0":
        print("\nhow to bypass a blocked website:")
        print("Start by turning off the internet, then turn it back on while reloading the tab.\n")
    elif ask == "9":
        print("\nALL LINKS:")
        for key, link in links.items():
            print(f"{key}: {link}")
        print()
    elif ask in links:
        print(f"\nOpening {links[ask]} in your browser...\n")
        webbrowser.open(links[ask])
    else:
        print("\nInvalid option. Try again.\n")
