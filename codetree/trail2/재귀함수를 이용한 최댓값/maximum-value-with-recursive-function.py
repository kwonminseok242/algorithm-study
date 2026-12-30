n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
max = 0
def f(n,max):
    if n <= 0:
        return max
    if arr[n-1] >= max:
        max = arr[n-1]
    return f(n-1,max)

print(f(n,max))
