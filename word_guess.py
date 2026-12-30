import random
import time
import csv
import os
from datetime import datetime

os.system("")
words = {
    3: ["ant", "bat", "cat", "dog", "fox", "owl", "hat", "cup"],
    4: ["bird", "cake", "duck", "game", "gold", "lion", "book", "door"],
    5: ["apple", "beach", "chair", "grape", "house", "piano", "river", "music"],
    6: ["basket", "camera", "castle", "flower", "garden", "island", "button", "forest"],
    7: ["balloon", "captain", "dolphin", "kitchen", "lantern", "library", "chicken", "diamond"],
    8: ["birthday", "computer", "elephant", "mountain", "notebook", "hospital", "festival", "painting"],
    9: ["adventure", "chocolate", "knowledge", "landscape", "telephone", "wonderful", "butterfly", "pineapple"],
}

colors = {"green": "\033[32m", "yellow": "\033[33m", "red": "\033[31m"}
reset = "\033[0m"

def check_guess(secret, guess):
    result = ["red"] * len(secret)
    left = list(secret)

    for i in range(len(secret)):
        if guess[i] == secret[i]:
            result[i] = "green"
            left[i] = None

    for i in range(len(secret)):
        if result[i] != "green" and guess[i] in left:
            result[i] = "yellow"
            left.remove(guess[i])

    return result


def show_row(guess, result):
    for letter, color in zip(guess, result):
        print(colors[color] + letter.upper() + reset, end=" ", flush=True)
        time.sleep(0.3)
    print()


def save_game(name, word, result, tries):
    new_file = not os.path.exists("history.csv")
    with open("history.csv", "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["date", "player", "word", "result", "tries"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), name, word, result, tries])


def show_history():
    if not os.path.exists("history.csv"):
        print("No games played yet.")
        return
    with open("history.csv") as f:
        for row in csv.reader(f):
            print(" | ".join(row))


def play(name):
    while True:
        length = input("How many letters? (3-9): ")
        if length.isdigit() and int(length) in words:
            length = int(length)
            break
        print("Enter a number from 3 to 9.")

    secret = random.choice(words[length])
    print(f"Hint: starts with '{secret[0].upper()}'")

    won = False
    for turn in range(1, length + 1):
        guess = input(f"Try {turn}/{length}: ").strip().lower()
        while len(guess) != length or not guess.isalpha():
            guess = input(f"Enter a {length}-letter word: ").strip().lower()
        show_row(guess, check_guess(secret, guess))

        if guess == secret:
            won = True
            break

    if won:
        print("You guessed it!")
    else:
        print("Out of tries! The word was", secret)

    save_game(name, secret, "WIN" if won else "LOSS", turn)


name = input("Enter your name: ").strip() or "Player"

while True:
    choice = input("\n1. Play   2. History   3. Quit : ").strip()
    if choice == "1":
        play(name)
    elif choice == "2":
        show_history()
    elif choice == "3":
        print("Goodbye,", name)
        break
