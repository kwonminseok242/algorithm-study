import math


def lcm_rec(arr):
    if len(arr) == 1:
        return arr[0]
    return math.lcm(lcm_rec(arr[:-1]), arr[-1])


n = int(input())
arr = list(map(int, input().split()))
print(lcm_rec(arr))