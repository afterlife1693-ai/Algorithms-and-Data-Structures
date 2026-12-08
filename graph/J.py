from sys import stdin

n, m = map(int, stdin.readline().split())

pos = [0] * (n + 1)
edges = []

for _ in range(m):
    u, v = map(int, stdin.readline().split())
    edges.append((u, v))

perm = list(map(int, stdin.readline().split()))
for i in range(n):
    pos[perm[i]] = i

ok = True
for u, v in edges:
    if pos[u] > pos[v]:
        ok = False
        break

print('YES' if ok else 'NO')