import random

def gambling_game():
    balance = 100  # starting money
    print("🎰 Welcome to Python Slots! 🎰")
    print("You start with $100. Try your luck!\n")

    while balance > 0:
        print(f"Current Balance: ${balance}")
        try:
            bet = int(input("Enter your bet (0 to quit): "))
        except ValueError:
            print("Invalid input. Try again.\n")
            continue

        if bet == 0:
            print("You left the game with ${}".format(balance))
            break

        if bet > balance:
            print("You don’t have enough money!\n")
            continue

        balance -= bet

        # Slot machine spins
        slots = [random.randint(1, 5) for _ in range(3)]
        print("Spinning... 🎲")
        print(f"[ {slots[0]} ] [ {slots[1]} ] [ {slots[2]} ]")

        # Winning conditions
        if slots[0] == slots[1] == slots[2]:
            win = bet * 5
            balance += win
            print(f"JACKPOT! 🎉 You won ${win}!\n")
        elif slots[0] == slots[1] or slots[1] == slots[2] or slots[0] == slots[2]:
            win = bet * 2
            balance += win
            print(f"You matched 2 numbers! You won ${win}!\n")
        else:
            print("No luck this time. You lost your bet.\n")

    if balance <= 0:
        print("💀 You're out of money! Game over.")

gambling_game()