import sys
sys.stdin = open('input.txt')

from heapq import heappop, heappush

dy = [-1, 1, 0, 0]
dx = [0, 0, -1, 1]

def dijkstra (y, x):
    dists = [[int(21e8)] * n for _ in range (n)]
    dists[y][x] = arr[y][x]
    pq = [(arr[y][x], y, x)]
    while pq:
        dist, cy, cx = heappop(pq)
        if dists[cy][cx] < dist:
            continue
        for a in range (4):
            ny, nx = cy + dy[a], cx + dx[a]
            if 0 <= ny < n and 0 <= nx < n and arr[ny][nx] != '#':
                new_dist = dist + arr[ny][nx]
                if new_dist < dists[ny][nx]:
                    dists[ny][nx] = new_dist
                    heappush(pq, (new_dist, ny, nx))
    max_num = 0
    for i in range (n):
        for j in range (n):
            if dists[i][j] != int(21e8):
                max_num = max(max_num, dists[i][j])
    return max_num

T = int(input())

for tc in range (1, T+1):
    y, x = map(int,input().split())
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range (n)]
    for i in range(n):
        for j in range(n):
            if arr[i][j] == -1:
                arr[i][j] = '#'
    
    
    total = dijkstra(y, x)

    print(f'#{tc} {total}')