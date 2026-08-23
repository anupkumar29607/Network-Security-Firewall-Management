import itertools
import string
import time

def brute_force_simulation(target, max_length=4):
    characters = string.ascii_lowercase + string.digits
    attempts = 0
    start = time.time()

    for length in range(1, max_length + 1):
        for combination in itertools.product(characters, repeat=length):
            guess = "".join(combination)
            attempts += 1

            if guess == target:
                elapsed = time.time() - start
                return guess, attempts, elapsed

    return None, attempts, time.time() - start


def run():
    print("LOCAL BRUTE-FORCE SIMULATION")
    print("Use a short lowercase/digit password for a quick demonstration.")
    target = input("Enter target password (max 4 characters): ").strip()

    if not target or len(target) > 4:
        print("Please enter a non-empty password of maximum 4 characters.")
        return

    if any(ch not in (string.ascii_lowercase + string.digits) for ch in target):
        print("Use only lowercase letters and digits for this demonstration.")
        return

    guess, attempts, elapsed = brute_force_simulation(target)

    if guess:
        print("\nPassword found:", guess)
        print("Attempts:", attempts)
        print("Time: {:.6f} seconds".format(elapsed))
    else:
        print("\nPassword was not found within the search space.")
        print("Attempts:", attempts)
