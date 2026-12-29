N = int(input())

# Please write your code here.

def f(n):
    if n <= 0:
        return 0
    return n+f(n-2)

def df(n):
    if n <= 0:
        return 0
    return n + df(n-2)

if N%2 == 0:
    print(f(N))
else:
    print(df(N))