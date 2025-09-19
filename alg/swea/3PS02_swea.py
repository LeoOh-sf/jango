import sys
sys.stdin = open('input.txt')

from heapq import heappush, heappop

def prim(start_node):
    pq = [(0, start_node)]
    MST = [0] * N
    min_weight = 0

    while pq:
        weight, node = heappop(pq)
        if MST[node]:
            continue
        MST[node] = 1
        min_weight += weight

        for next_node in range(N):
            if MST[next_node]:
                continue
            heappush(pq, (graph[node][next_node], next_node))
    return min_weight

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    X = list(map(int, input().split()))
    Y = list(map(int, input().split()))
    E = float(input())

    graph = [[0]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1, N):
            dist = (X[i]-X[j])**2 + (Y[i]-Y[j])**2
            graph[i][j] = dist
            graph[j][i] = dist

    result = prim(0)
    cost = round(result * E)
    print(f'#{tc} {cost}')
