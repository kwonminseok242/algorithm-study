n = int(input())

# Please write your code here.
def num(x: int):
    if x <=0:
        return
    num(x-1)
    print(x, end=" ")

def reverse_num(x: int):
    if x <= 0:
        return
    print(x, end=" ")
    reverse_num(x-1)

num(n)
print()
reverse_num(n)