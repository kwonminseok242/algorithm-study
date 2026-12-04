a, b = map(int, input().split())

# Please write your code here.
def cond(a,b):
    if a > b:
        a+=25
        b*=2
    else:
        a*=2
        b+=25
    return print(a,b)

cond(a,b)
