from collections import deque

def solution(progresses, speeds):
    q = deque(zip(progresses, speeds))
    answer = []
    day = 0
    while q:
        day += 1
        cnt = 0
        while q and q[0][0] + q[0][1] * day >= 100:
            q.popleft()
            cnt += 1
        if cnt > 0:
            answer.append(cnt)
    return answer