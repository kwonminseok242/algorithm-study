n = int(input())

# Please write your code here.
def star(x: int):
    if x <= 0:
        return
    print("* "*x)
    star(x-1)
    print("* "*x)

star(n)