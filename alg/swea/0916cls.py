### prim
# import sys
# sys.stdin = open('input.txt')

# from heapq import heappush, heappop
# # 1. 특정 정점 스타트 -> 가장 가중치가 작은 노드 부터 이동 -> 작은 노드를 우선 꺼내기 위해 우선순위 큐 활용

# def prim(start_node):
#     pq = [(0, start_node)] # 우선순위 큐는 앞의 데이터 기준으로 정렬이라 이게 더 편함 (가중치, 노드) 형태
#     MST = [0] * v # visited 역활
#     min_weight = 0

#     while pq:
#         weight, node = heappop(pq)
#         if MST[node]:
#             continue
#         MST[node] = 1
#         min_weight += weight
#         for next_node in range (v):
#             if graph[node][next_node] == 0:
#                 continue
#             if MST[next_node]:
#                 continue
#             # hepq에서 나와야지만 방문 처리 아니라면 방문 처리가 안 될 수도
#             heappush(pq, (graph[node])[next_node], next_node)
#     return min_weight

# v, e = map(int, input().split())
# graph = [[0] * v for _ in range (v)] # 인접행렬

# for _ in range (e):
#     start, end, weight = map(int, input().split())
#     graph[start][end] = weight
#     graph[end][start] = weight

# result = prim(1)

# print(f'{result}')

### krustal

# import sys
# sys.stdin = open('input.txt')

# def union(x,y):
#     rx = find_set(x)
#     ry = find_set(y)
#     if rx == ry:
#         return
#     if rx < ry:
#         parents[ry] = rx
#     else: 
#         parents[rx] = ry

# v,e = map(int, input().split())

# edges = []

# for _ in range (e):
#     start, end, weight = map(int, input().split())
#     edges.append((start, end, weight))

# edges.sort(key=lambda x: x[2])
# print(edges)

# cnt = 0
# result = 0

# def find_set (x):
#     if x == parents[x]:
#         return x
#     find_set(parents[x]) == find_set(parents[x])
#     return parents[x]

# parents = [i for i in range(v)]

# for u,v, w in edges:
#     if find_set(u) != find_set(v):
#         print(u, v, w)
#         union(u,v)
#         cnt += 1
#         result += w

#     if cnt == v-1:
#         break

# print(result)

### dijikstra

import sys
sys.stdin = open('input.txt')

from heapq import heappop, heappush

def dijkstra(start_node):
    pq = [(0, start_node)]
    dists = [INF] * v
    dists[start_node] = 0

    while pq:
        dist, node = heappop(pq)
        if dists[node] < dist:
            continue
        for next_dist, next_node in graph[node]:
            new_dist = dist + next_dist

            if dists[next_node] <= new_dist:
                continue

            dists[next_node] = new_dist
            heappush(pq, (new_dist, next_node))
    return dists

INF = int(21e8)

v, e = map(int, input().split())

start_node = 0
graph = [[] for _ in range (v)]

for _ in range(E):
    start, end, weight = map(int, input().split())
    graph[start].append((weight, end))  # [주의] 단방향

# 출발지로부터 모든 최단거리
result = dijkstra(0)
print(result)

