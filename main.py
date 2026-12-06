SPECIAL_CHARS = set(
    "!@#$%^&*()-_=+[]{}\\|;:'\",.<>/?`~"
)

RULES = [
    "Must be at least 8 characters long.",
    "Must contain at least one capitalized alphabet.",
    "Must contain at least one numerical character (0-9).",
    "Must contain at least one special character.",
]


def evaluate_password(pw: str) -> tuple[bool, float, list[str]]:
    has_upper = any(ch.isupper() for ch in pw)
    has_digit = any(ch.isdigit() for ch in pw)
    has_special = any(ch in SPECIAL_CHARS for ch in pw)

    checks = [
        len(pw) >= 8,
        has_upper,
        has_digit,
        has_special,
    ]

    passed = sum(checks)
    percent = (passed / len(checks)) * 100
    is_strong = passed == len(checks)
    return is_strong, percent, checks


def main() -> None:
    while True:
        in_pass = input("Enter your password: ")
        is_strong, percent, _ = evaluate_password(in_pass)

        if is_strong:
            print(f"Password is strong ({percent:.0f}%)")
            break
        else:
            print(f"Password is weak ({percent:.0f}%)")
            print("Rules for a strong password:")
            for rule in RULES:
                print(f"- {rule}")


if __name__ == "__main__":
    main()