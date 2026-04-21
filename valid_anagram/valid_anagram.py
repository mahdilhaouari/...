#!/usr/bin/env python3

def Anagram(s1: str, s2: str):
        if len(s1) != len(s2):
            return False
        return sorted(s1) == sorted(s2)


def main() -> None:
    print(Anagram("racecar", "carrace"))  # True
    print(Anagram("jar", "jam"))          # False
    print(Anagram("listen", "silent"))    # True
    print(Anagram("aabbcc", "abcabc"))    # True
    print(Anagram("abc", "ab"))           # False


if __name__ == "__main__":
    main()
