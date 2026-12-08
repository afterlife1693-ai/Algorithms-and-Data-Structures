from sys import stdin

n = int(''.join(stdin.readline().split()))
mat = []

for i in range(n):
    stroke = list(map(int, stdin.readline().split()))
    mat.append(stroke)
    
if mat[-1][-1] != 0:
    print('NO')
    raise SystemExit

for row in range(n-1):
    for col in range(row+1, n):
        if mat[col][row] != mat[row][col]:
            print('NO')
            raise SystemExit
    if mat[row][row] != 0:
        print('NO')
        break      
else:
    print('YES')

    
