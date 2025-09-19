# v, e = map(int, input())

# graph = [[0] * (v+1) for _ in range (v+1)]
# for _ in range (e):
#     start, end = map(int, input().split())
#     graph[start][end] =1 # 단방향
#     #graph[end][start] = 1 양방향

# for row in graph[0]:
#     print(row[1:])

# # 인접 리스트 (연결된 간선만 저장)

# graph = [[0] * (v+1) for _ in range (v+1)]
# for _ in range (e):
#     start, end = map(int, input().split())
#     graph[start].append(end)
#     graph[end].append(start)
# for row in graph[1:]:
#     print(row)

# def dfs (node):
#     visited[node] = True
#     print(node, end=' ')
#     for next_node in graph[node]:
#         if visited[next_node]:
#             continue
#         visited[next_node] = 1
#         dfs(next_node)
# dfs(0)



# from collections import deque

# def bfs(start_node):
#     q = deque([start_node])

#     while q:
#         now = q.popleft()
#         print(now, end='')

#         for next_node in graph[now]:
#             if visited[next_node]:
#                 continue
#             visited[next_node] = 1
#             q.append(next_node)
# V, E = map(int, input().split())
# graph = [[] for _ in range (V+1)]
# for _ in range (V+1):
#     start, end = map(int, input().split())
#     graph[start].append(end)
# #     graph[end].append(start)



# def make_set(n):
#     # n까지의 원소를 자기 자신이 대표라고 설정
#     parents = [i for i in range (n+1)]
#     return parents

# def find_set(x):
#     # 자기 자신이 부모와 동일하면 = 집합의 대표자
#     if x == parents(x):
#         return x
#     # x의 부모노드를 기준으로 부모를 검색
#     find_set(parents[x])

# def union(x, y):
#     # x y의 대표자 탐색
#     rep_x = find_set(x)
#     rep_y = find_set(y)

#     # 만약 같은 집합이면 
#     if rep_x == rep_y:
#         return # 같은 집합을 뭐하러 합침
    
#     # 더 작은쪽을 큰쪽에 연결하는 조건 추가
#     if rep_x < rep_y:
#         parents[rep_y] = rep_x
#     else:
#         parents[rep_x] = rep_y

# n = 6
# parents = make_set(n)



# import sys
# sys.stdin = open('input.txt')

# def make_set():
#     parents = [i for i in range(N+1)]
#     return parents

# def find_set(x):
#     if x == parents[x]:
#         return x
#     parents[x] = find_set (parents[x])
#     return parents[x]

# def union(x, y):
#     rx = find_set(x)
#     ry = find_set(y)
#     if rx == ry:
#         return
#     parents[ry] = rx

# T = int(input())
# for tc in range (1, T+1):
#     N, Q = map(int, input().split())
#     parents = [i for i in range(N+1)]
#     result = []
#     for _ in range (Q):
#         K, A, B = map(int, input().split())
#         if K == 0:
#             if find_set(A) == find_set(B):
#                 result.append('Yes')
#             else:
#                 result.append('No')
#         else:
#             union(A,B)
#     print(f'#{tc}', *result)

# import sys
# sys.stdin = open('input.txt')

# def find_set(x):
#     if x == parents[x]:
#         return x
#     parents[x] = find_set (parents[x])
#     return parents[x]

# def union(x, y):
#     rx = find_set(x)
#     ry = find_set(y)
#     if rx == ry:
#         return
#     parents[ry] = rx
#     return True

# def solution():
#     for i in range (N):
#         for j in range (i+1, N):
#             if graph[i][j] == 1:
#                 continue
#             if not union (i, j):
#                 return False
#     return True
    

# T = int(input())
# for tc in range (1, T+1):
#     N = int(input())
#     graph = [list(map(int, input().split())) for _ in range (N)]
#     parents = [i for i in range(N+1)]
    
#     result = solution()

#     if result:
#         print(f'#{tc} STABLE')
#     else:
#         print(f'#{tc} WARNING')


def find_set(x):
    if x == parents[x]:
        return x
    parents[x] = find_set (parents[x])
    return parents[x]

def union(x, y):
    rx = find_set(x)
    ry = find_set(y)
    if rx == ry:
        return False
    parents[rx] = ry
    return True

def solution(N, graph):
    global parents
    parents = [i for i in range(N+1)]
    for i in range (N):
        for j in range (i+1, N):
            if graph[i][j] == 0:
                continue
            if not union (i, j):
                return False
    return True
    

T = int(input())
for tc in range (1, T+1):
    N = int(input())
    graph = [list(map(int, input().split())) for _ in range (N)]
    result = solution(N, graph)

    if result:
        print(f'#{tc} STABLE')
    else:
        print(f'#{tc} WARNING')