from sys import stdin

n = int(stdin.readline())
mat = []
for i in range(n):
    mat.append(list(map(int, stdin.readline().split())))

visited = [0] * n  # 0 - не посещена, 1 - в стеке, 2 - обработана
has_cycle = False

def dfs(s):
    global has_cycle
    visited[s] = 1
    for i in range(n):
        if mat[s][i] == 1:
            if visited[i] == 1:
                has_cycle = True
                return
            if visited[i] == 0:
                dfs(i)
                if has_cycle:
                    return
    visited[s] = 2

for v in range(n):
    if visited[v] == 0:
        dfs(v)
        if has_cycle:
            break

print(1 if has_cycle else 0)