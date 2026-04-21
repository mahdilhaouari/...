#!/usr/bin/env python3

def bracket_validator(s: str) -> bool:
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return len(stack) == 0

def main() -> None:
    print(bracket_validator("()"))
    print(bracket_validator("([{}])"))
    print(bracket_validator("(]"))


if __name__ == "__main__":
    main()
