from pathlib import Path
import time

WORDLIST = Path(__file__).resolve().parent.parent / "data" / "passwords.txt"

def dictionary_attack(target):
    attempts = 0
    start = time.time()

    with open(WORDLIST, "r", encoding="utf-8") as file:
        for line in file:
            guess = line.strip()
            if not guess:
                continue

            attempts += 1

            if guess == target:
                return guess, attempts, time.time() - start

    return None, attempts, time.time() - start


def run():
    print("LOCAL DICTIONARY ATTACK SIMULATION")
    target = input("Enter target password from the local wordlist: ").strip()

    guess, attempts, elapsed = dictionary_attack(target)

    if guess:
        print("\nPassword found:", guess)
        print("Attempts:", attempts)
        print("Time: {:.6f} seconds".format(elapsed))
    else:
        print("\nPassword was not found in the local wordlist.")
        print("Attempts:", attempts)
