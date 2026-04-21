from collections import deque

def py_twist_sequence(list1:list, n) -> list:
    a = deque(list1)
    a.rotate(n)
    return list(a)
# or

def twister(nums, n):
    if not nums:
        return []

    n = n % len(nums)
    return nums[-n:] + nums[:-n]
b = [1,2,3,4,5]
b = twister(b, 1)
print(b)