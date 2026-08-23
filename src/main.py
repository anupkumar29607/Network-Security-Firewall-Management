from password_checker import run as password_checker
from brute_force import run as brute_force
from dictionary_attack import run as dictionary_attack
from hashing import run as hashing
from firewall import run as firewall


def security_recommendations():
    print("\nSECURITY RECOMMENDATIONS")
    print("-" * 45)
    recommendations = [
        "Use long, unique passwords.",
        "Use uppercase, lowercase, numbers and special characters.",
        "Never store passwords in plaintext.",
        "Use a unique salt for every password.",
        "Use slow password-hashing algorithms such as PBKDF2, bcrypt or Argon2.",
        "Enable multi-factor authentication where possible.",
        "Use firewall rules to restrict suspicious sources.",
        "Review and update firewall rules regularly.",
        "Monitor failed login attempts and unusual activity.",
        "Avoid reusing passwords across different services."
    ]

    for number, item in enumerate(recommendations, start=1):
        print("{}. {}".format(number, item))


def main():
    while True:
        print("\n" + "=" * 55)
        print(" NETWORK SECURITY & FIREWALL MANAGEMENT LAB")
        print("=" * 55)
        print("1. Password Strength Checker")
        print("2. Brute-Force Attack Simulation")
        print("3. Dictionary Attack Simulation")
        print("4. Salting & Hashing Demonstration")
        print("5. Firewall Rule Simulation")
        print("6. Security Recommendations")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            password_checker()
        elif choice == "2":
            brute_force()
        elif choice == "3":
            dictionary_attack()
        elif choice == "4":
            hashing()
        elif choice == "5":
            firewall()
        elif choice == "6":
            security_recommendations()
        elif choice == "7":
            print("Exiting project. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
