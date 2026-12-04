A = input()

def cond(A):
    return len(set(A.lower())) >=2 

if cond(A):
    print("Yes")
else:
    print('No')


# Please write your code here.