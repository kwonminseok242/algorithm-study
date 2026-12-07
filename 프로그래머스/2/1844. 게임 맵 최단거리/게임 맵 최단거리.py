from collections import deque
def solution(maps): # bfs로 풀어야겠다. 지도는 무조건 bfs라고 했던 거 같아.
    n, m = len(maps), len(maps[0]) # n은 행, m은 열
    dist = [[0]*m for _ in range(n)]
    dist[0][0] = 1
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]
    q = deque()
    q.append((0,0))    
    
    def in_range(x,y):
        return 0 <= x < n and 0 <= y < m
        
    while q:
        x, y = q.popleft()
        for dx, dy in dirs:
            nx, ny = x+dx, y+dy
            if in_range(nx,ny) and maps[nx][ny] == 1 and dist[nx][ny] == 0:
                
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx,ny))
                
    return dist[n-1][m-1] if dist[n-1][m-1] else -1