
from sys import stdin, setrecursionlimit

n, m = map(int, stdin.readline().split())

mat = [[] for _ in range(n + 1)]
setrecursionlimit(10**6)

for _ in range(m):
    row, col = map(int, stdin.readline().split())
    mat[row].append(col)
    mat[col].append(row)

res = []
visited = set()

def dfs(s):
    visited.add(s)
    component.append(s)

    for v in mat[s]:
        if v not in visited:
            dfs(v)

for v in range(1, n + 1):
    if v not in visited:
        component = []
        dfs(v)
        res.append(component)

print(len(res))
for comp in res:
    print(len(comp))
    print(*comp)
