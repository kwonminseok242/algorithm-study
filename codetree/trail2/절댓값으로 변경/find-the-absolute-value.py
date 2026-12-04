n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.

def cond(arr):
    k = []
    for i in arr:
        f = abs(i)
        k.append(f)
    return print(*k)

cond(arr)
