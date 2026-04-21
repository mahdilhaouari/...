#!/usr/bin/env python3

def keep_letters(s: str) -> str:
    return ''.join(c for c in s if c.isalnum())

def reverse_one(s: str) -> str:
    z = ''.join(reversed(s))
    return z

def is_palindrom(c:str):
    s = c.lower()
    a = keep_letters(s)
    b = reverse_one(a)
    if a == b:
        return True
    return False


def main() -> None:
    print(is_palindrom("Was it a car or a cat I saw?"))  # True
    print(is_palindrom("tab a cat"))  # False
    print(is_palindrom("A man, a plan, a canal: Panama"))  # True
    print(is_palindrom("No lemon, no melon"))  # True


if __name__ == "__main__":
    main()
