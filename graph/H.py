from sys import stdin
from collections import deque

n = int(stdin.readline())
mat = []
for i in range(n):
    mat.append(list(map(int, stdin.readline().split())))

start, end = map(int, stdin.readline().split())

dist = [-1] * (n + 1)
parent = [-1] * (n + 1)

dist[start] = 0
queue = deque([start])

while queue:
    v = queue.popleft()
    for i in range(n):
        u = i + 1
        if mat[v - 1][i] == 1 and dist[u] == -1:
            dist[u] = dist[v] + 1
            parent[u] = v
            queue.append(u)

if dist[end] == -1:
    print(-1)
else:
    print(dist[end])
    if dist[end] > 0:
        path = []
        v = end
        while v != -1:
            path.append(v)
            v = parent[v]
        path.reverse()
        print(*path)