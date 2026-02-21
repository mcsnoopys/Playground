
import random
import os


def clear_screen():
    if os.name == 'nt':
        os.system("cls")


caps = 100

while True:
    print("="*30)
    print(" FALLOUT 1 CASINO ". center(30, "*"))
    print("="*30)
    print("+" + "-"*26 + "+")
    print(f"|    Current Caps: {caps:<8}|")
    print("+" + "-"*26 + "+")
    print(f"Choose a bet.")
    print("1. 5 Caps")
    print("2. 10 Caps")
    print("3. 25 Caps")
    print("4. 50 Caps")
    print("5. Exit")
    try:
        choice = int(input("Make your bet: "))
    except ValueError:
        print("invalid input. Please enter a number")
        input("Press enter to continue...")
        clear_screen()
        continue

    if choice == 1:
        bet = 5
    elif choice == 2:
        bet = 10
    elif choice == 3:
        bet = 25
    elif choice == 4:
        bet = 50
    elif choice == 5:
        break
    else:
        print("Invalid choice.")
        input("Press enter to continue...")
        clear_screen()
        continue

    if caps > bet:
        caps -= bet
        roll = random.randint(1, 4)
        if roll == 1:
            print("You lost")
        elif roll == 2:
            caps += bet
            print("You push! Bet is returned")
        elif roll == 3:
            caps += bet * 2
            print("You doubled you bet!")
        elif roll == 4:
            caps += bet * 3
            print("You trippled your bet!")
        input("Press enter to continue...")
        clear_screen()

    else:
        print("Not enough caps!")
