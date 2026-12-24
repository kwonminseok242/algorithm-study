N = int(input())

# Please write your code here.
def d(n:int):
    if n <=0 :
        return
    print(n,end=" ")
    d(n-1)
    print(n,end=" ")

d(N)