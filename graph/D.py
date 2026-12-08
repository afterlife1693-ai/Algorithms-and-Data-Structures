from sys import stdin
global visited
visited = {}
n, start = list(map(int, stdin.readline().split()))
mat = []
for i in range(n):
    mat.append(list(map(int, stdin.readline().split())))

def dfs(s):
    visited[s] = True
    for i in range(n):
        if mat[s-1][i] == 1:
            v = i+1
            if v not in visited:
                dfs(v)
            
dfs(start)

print(len(visited))