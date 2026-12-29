import random
import secrets
import string

# 1. Basic random module usage (games, simulations, sampling)
dice_roll = random.randint(1, 6)
print("Dice roll:", dice_roll)

languages = ["Python", "C++", "Java", "Go", "Rust"]
print("Random pick:", random.choice(languages))
print("Pick 2 unique:", random.sample(languages, k=2))

deck = [1, 2, 3, 4, 5]
random.shuffle(deck)
print("Shuffled list:", deck)


# 2. secrets module (cryptographically strong random values for passwords/tokens)
def generate_password(length: int = 12) -> str:
    if length < 4:
        raise ValueError("Password length should be at least 4.")

    # Guarantee at least one character from each category
    chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%^&*"),
    ]

    pool = string.ascii_letters + string.digits + "!@#$%^&*"
    chars.extend(secrets.choice(pool) for _ in range(length - 4))

    # Shuffle securely before joining
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


print("\nGenerated password:", generate_password(12))
print("Random OTP (6 digits):", f"{secrets.randbelow(1000000):06d}")
print("URL-safe token:", secrets.token_urlsafe(16))
