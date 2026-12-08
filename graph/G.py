from sys import stdin, setrecursionlimit

n, m = map(int, stdin.readline().split())
mat = [[] for _ in range(n + 1)]
setrecursionlimit(10**6)

for _ in range(m):
    a, b = map(int, stdin.readline().split())
    mat[a].append(b)
    mat[b].append(a)

visited = set()
has_cycle = False

def dfs(s, parent):
    global has_cycle
    visited.add(s)
    for v in mat[s]:
        if v == parent:
            continue
        if v in visited:
            has_cycle = True
            return
        dfs(v, s)
        if has_cycle:
            return

dfs(1, 0)
if has_cycle or len(visited) != n:
    print('NO')
else:
    print('YES')