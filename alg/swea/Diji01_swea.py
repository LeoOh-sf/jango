import sys
sys.stdin = open('input.txt')

from heapq import heappop, heappush

def dijkstra(start_node):
    dists = [float('inf')] * n
    dists[start_node] = 0
    pq = [(0, start_node)]

    while pq:
        dist, node = heappop(pq)
        if dists[node] < dist:
            continue # 더 작은 값이 이미 저장되어있다면 볼 필요 없다
        for next_dist, next_node in graph[node]:
            new_dist = dist + next_dist 
            if dists[next_node] <= new_dist:
                continue
            dists[next_node] = new_dist
            heappush(pq, (new_dist, next_node))
    return dists[n-1]

T = int(input())

for tc in range(1, T+1):
    n, e = map(int, input().split())
    graph = [[] for _ in range(n)]

    for _ in range (e):
        start, end, dist = map(int, input().split())
        graph[start].append((dist, end))
    
    result = dijkstra(0)

    if result != float('inf'):
        print(f'#{tc} {result}')
    else:
        print(f'#{tc} impossible')