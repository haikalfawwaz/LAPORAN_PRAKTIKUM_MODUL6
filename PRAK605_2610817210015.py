n = int(input())

elem_a = []
while len(elem_a) < n * n:
    baris = input().split()
    for token in baris:
        if token.lstrip("-").isdigit():
            elem_a.append(int(token))

elem_b = []
while len(elem_b) < n * n:
    baris = input().split()
    for token in baris:
        if token.lstrip("-").isdigit():
            elem_b.append(int(token))

A = [[elem_a[i * n + j] for j in range(n)] for i in range(n)]
B = [[elem_b[i * n + j] for j in range(n)] for i in range(n)]

print("Matriks AXB")
for i in range(n):
    row = []
    for j in range(n):
        total = sum(A[i][k] * B[k][j] for k in range(n))
        row.append(str(total))
    print(" ".join(row))