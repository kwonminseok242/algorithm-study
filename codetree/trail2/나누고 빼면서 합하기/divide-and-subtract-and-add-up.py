n, m = map(int, input().split())
A = list(map(int, input().split()))

# Please write your code here.
if m == 1:
    answer = A[0]
else:
    answer = A[m-1]

while m != 1:
    if m%2 !=0:
        m -=1
        m = int(m)
        answer += A[m-1]
    else:
        m/=2
        m = int(m)
        answer += A[m-1]

print(answer)
    