import hashlib
import secrets

def create_password_hash(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100_000
    )
    return salt.hex(), password_hash.hex()


def verify_password(password, salt_hex, hash_hex):
    salt = bytes.fromhex(salt_hex)
    expected = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100_000
    ).hex()

    return secrets.compare_digest(expected, hash_hex)


def run():
    print("SALTING & HASHING DEMONSTRATION")
    password = input("Enter a password: ")

    salt, password_hash = create_password_hash(password)

    print("\nGenerated salt:")
    print(salt)

    print("\nPBKDF2-SHA256 hash:")
    print(password_hash)

    print("\nVerification test:")
    test_password = input("Enter password again for verification: ")

    if verify_password(test_password, salt, password_hash):
        print("Result: Password verified successfully.")
    else:
        print("Result: Password verification failed.")

    print("\nNote: The original password is not stored by this demonstration.")
