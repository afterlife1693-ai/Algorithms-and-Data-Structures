from sys import stdin
n, m = list(map(int, stdin.readline().split()))
mat = []

for row in range(1, n+1):
    columns = [i for i in range(1, n+1) if i != row]
    mat.append(columns)
# print(mat)

for i in range(m):
    dot = list(map(int, stdin.readline().split()))
    row, col = dot
    if col in mat[row-1]:
        mat[row-1].remove(col)
        mat[col-1].remove(row)

for arr in mat:
    if arr != []:
        print('NO')
        break
else:
    print('YES')
