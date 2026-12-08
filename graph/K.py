from sys import stdin

n = int(stdin.readline())
parents = list(map(int, stdin.readline().split()))

tin = [0] * (n + 1)
tout = [0] * (n + 1)
children = [[] for _ in range(n + 1)]
root = 1

for i in range(1, n + 1):
    p = parents[i - 1]
    if p == 0:
        root = i
    else:
        children[p].append(i)

timer = 0

def dfs(v):
    global timer
    timer += 1
    tin[v] = timer
    for u in children[v]:
        dfs(u)
    timer += 1
    tout[v] = timer

dfs(root)

m = int(stdin.readline())
for _ in range(m):
    a, b = map(int, stdin.readline().split())
    if tin[a] <= tin[b] and tout[b] <= tout[a]:
        print(1)
    else:
        print(0)