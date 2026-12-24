n = int(input())

# Please write your code here.
def tree(x:int):
    if x <=0:
        return
    tree(x-1)
    print("*"*x)

tree(n)

