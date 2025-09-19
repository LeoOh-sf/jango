import sys
sys.stdin = open('input.txt')
from heapq import heappop, heappush

dy = [-1, 1, 0, 0]
dx = [0, 0, -1, 1]
INF = int(21e8)

def dijkstra(sy, sx):
    dists = [[INF] * N for _ in range(N)]
    dists[sy][sx] = arr[sy][sx]
    pq = [(arr[sy][sx], sy, sx)]   

    while pq:
        dist, y, x = heappop(pq)
        if dists[y][x] < dist:
            continue

        for k in range(4):
            ny, nx = y + dy[k], x + dx[k]  
            if 0 <= ny < N and 0 <= nx < N:
                # print("y,x:", y, x, "-> ny,nx:", ny, nx)
                nd = dist + arr[ny][nx]  
                if nd < dists[ny][nx]:
                    dists[ny][nx] = nd
                    heappush(pq, (nd, ny, nx))
    return dists[N-1][N-1]

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().strip())) for _ in range(N)]
    result = dijkstra(0, 0)
    print(f'#{tc} {result}')
    