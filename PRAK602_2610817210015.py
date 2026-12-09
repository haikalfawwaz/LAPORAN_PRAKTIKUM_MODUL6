n = int(input())
zetsu = []

while len(zetsu) < n:
    zetsu.extend(map(int, input().split()))

hasil = [str(zetsu[i] * (i + 1)) for i in range(n)]
print(" ".join(hasil))