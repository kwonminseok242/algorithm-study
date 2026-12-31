n = int(input())

# Please write your code here.
def f(n,temp):
    if n <= 1:
        return temp
    if n%2 == 0:
        n/=2
        temp+=1
    else:
        n = n*3 +1
        temp+=1
    return f(n,temp)

print(f(n,0))