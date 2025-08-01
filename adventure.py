import sys
import time

def delay_print(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.02)
    print()

def start():
    delay_print("🌲 You wake up in a dark forest.")
    delay_print("A path splits into two: left (l) or right (r).")
    choice = input("Which way do you go? (l/r): ").lower()
    if choice == "l":
        left_path()
    elif choice == "r":
        right_path()
    else:
        delay_print("❌ Invalid choice.")
        start()

def left_path():
    delay_print("🦴 You encounter a wild wolf!")
    delay_print("Do you fight (f) or run (r)?")
    choice = input("Choose: (f/r): ").lower()
    if choice == "f":
        delay_print("⚔️ You bravely fight and win! 🏆")
        end_game(True)
    elif choice == "r":
        delay_print("🏃 You run and trip over a rock...")
        end_game(False)
    else:
        delay_print("❌ Invalid choice.")
        left_path()

def right_path():
    delay_print("💰 You find a mysterious chest.")
    delay_print("Do you open it? (y/n)")
    choice = input("Choose: (y/n): ").lower()
    if choice == "y":
        delay_print("✨ You found gold! You're rich! 🪙")
        end_game(True)
    elif choice == "n":
        delay_print("You walk away, but regret it forever.")
        end_game(False)
    else:
        delay_print("❌ Invalid choice.")
        right_path()

def end_game(victory):
    if victory:
        delay_print("🎉 Congratulations, you survived your adventure!")
    else:
        delay_print("💀 Game Over. Better luck next time.")
    play_again = input("Play again? (y/n): ").lower()
    if play_again == "y":
        start()
    else:
        delay_print("👋 Goodbye!")
        exit()

if __name__ == "__main__":
    start()
 
