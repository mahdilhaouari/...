#!/usr/bin/env python3
def merg_and_sort(list1: list, list2: list) -> list:
    if list1 is None or list1 == []:
        return list(sorted(list2)) if list2 is not None else []
    elif list2 is None or list2 == []:
        return list(sorted(list1)) if list1 is not None else []

    sorted_list = list1 + list2
    return list(sorted(sorted_list))

def main() -> None:
    print(merg_and_sort([1, 3, 5], [2, 4, 6]))      # [6, 5, 4, 3, 2, 1]
    print(merg_and_sort([10, 2], [3, 7, 2]))        # [10, 7, 3, 2, 2]
    print(merg_and_sort([], [1, 2, 3]))             # [3, 2, 1]
    print(merg_and_sort([], []))                    # []


if __name__ == "__main__":
    main()
