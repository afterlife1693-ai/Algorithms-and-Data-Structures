from sys import stdin 

n = int(''.join(stdin.readline().split()))
no_istok = set()
stok = set()

for i in range(n):
    count = 0
    stroke = list(map(int, stdin.readline().split()))
    
    for j in range(n):
        if stroke[j] == 1:
            count += 1
            no_istok.add(j+1)
    if count == 0:
        stok.add(i+1)
    
print(n - len(no_istok))
print(*[el for el in range(1, n+1) if el not in no_istok], sep='\n')
print(len(stok))
print(*[el for el in range(1, n+1) if el in stok], sep='\n')
    
