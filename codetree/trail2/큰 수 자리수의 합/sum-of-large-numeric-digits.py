a, b, c = map(int, input().split())

# Please write your code here.
def ssum(x:str,l:int):
    hap = 0
    for i in range(l):
        hap += int(x[i])
    return hap



def f(a,b,c):
    gop = a*b*c
    l = len(str(gop))
    return ssum(str(gop),l)

print(f(a,b,c))