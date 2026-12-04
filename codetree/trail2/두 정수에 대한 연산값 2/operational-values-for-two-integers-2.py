a, b = map(int, input().split())

# Please write your code here.

def cond(a,b):
    if a > b :
        b += 10
        a *= 2
    else:
        a += 10
        b *= 2
    return print(a,b)

cond(a,b)