1

import random
import string
from collections import Counter

LOWEST = 1
HIGHEST = 100
MAX_ATTEMPTS = 10
START_SCORE = 100
PENALTY = 10          # points lost for each wrong guess
TOP_N = 10
DEFAULT_FILE = "sample.txt"

# Apostrophes are deleted so "don't" stays one word ("dont").
# All other punctuation becomes a space, so "wait--what" stays two words.
APOSTROPHES = "'’‘"
SEPARATORS = "".join(c for c in string.punctuation if c != "'") + "“”—–…"
CLEANING_TABLE = str.maketrans(SEPARATORS, " " * len(SEPARATORS), APOSTROPHES)


# ---------- Number guessing game ----------

def read_guess():
    """Keep asking until the player types a whole number inside the range."""
    while True:
        entry = input(f"Your guess ({LOWEST}-{HIGHEST}): ").strip()
        try:
            guess = int(entry)
        except ValueError:
            print("Please type a whole number.")
            continue
        if LOWEST <= guess <= HIGHEST:
            return guess
        print(f"Stay between {LOWEST} and {HIGHEST}.")


def play_round():
    """Play one round and return the score (0 if the player loses)."""
    secret = random.randint(LOWEST, HIGHEST)  # chosen once per round
    print(f"\nI picked a number. You have {MAX_ATTEMPTS} attempts.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = read_guess()  # invalid entries do not use up an attempt
        if guess == secret:
            score = START_SCORE - PENALTY * (attempt - 1)
            print(f"Correct! Attempts: {attempt}  Score: {score}")
            return score
        hint = "Too high" if guess > secret else "Too low"
        print(f"{hint}. Attempts left: {MAX_ATTEMPTS - attempt}")

    print(f"Out of attempts. The number was {secret}.")
    print(f"Attempts: {MAX_ATTEMPTS}  Score: 0")
    return 0


def play_game(best_score):
    """Play rounds until the player stops. Return the best score so far."""
    while True:
        best_score = max(best_score, play_round())
        print(f"Best score: {best_score}")
        if input("Play again? (y/n): ").strip().lower() not in ("y", "yes"):
            return best_score


# ---------- Word counter ----------

def count_words(path):
    """Return a Counter of the words in a file, or None if it can't be read."""
    try:
        with open(path, encoding="utf-8-sig") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"File not found: {path}. Check the name and folder.")
    except UnicodeDecodeError:
        print(f"{path} is not a UTF-8 text file.")
    except OSError as error:
        print(f"Could not read {path}: {error.strerror}")
    else:
        return Counter(text.lower().translate(CLEANING_TABLE).split())
    return None


def show_word_report():
    """Ask for a file and print its totals and most common words."""
    path = input(f"File name (Enter for {DEFAULT_FILE}): ").strip() or DEFAULT_FILE
    counts = count_words(path)
    if counts is None:
        return
    if not counts:
        print("That file has no words to count.")
        return

    print(f"\nTotal words : {counts.total()}")
    print(f"Unique words: {len(counts)}\n")
    print(f"{'Word':<15}{'Count':>5}")
    print("-" * 20)
    for word, number in counts.most_common(TOP_N):
        print(f"{word:<15}{number:>5}")


# ---------- Menu ----------

def main():
    best_score = 0
    while True:
        print("\n1. Play the game\n2. Count words in a file\n3. Quit")
        choice = input("Choose 1-3: ").strip()
        if choice == "1":
            best_score = play_game(best_score)
        elif choice == "2":
            show_word_report()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
