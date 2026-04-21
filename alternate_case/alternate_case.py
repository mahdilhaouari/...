#!/usr/bin/env python3


def shadow_merge(s: str) -> str:
    flag = True
    a = s.upper()
    x = ""

    for b in a:
        if b.isalpha():
            if flag:
                x += b.lower()
                flag = False
            else:
                x += b
                flag = True
        else:
            x += b
    return x
            
x = "ab"
print(shadow_merge(x))

def main() -> None:
    print(shadow_merge("hello world"))  # "HeLlO WoRlD"
    print(shadow_merge("42madrid"))  # "42MaDrId"
    print(shadow_merge("python3.9 rocks!"))  # "PyThOn3.9 RoCkS!"
    print(shadow_merge("a!b?c"))  # "A!b?C"


if __name__ == "__main__":
    main()
