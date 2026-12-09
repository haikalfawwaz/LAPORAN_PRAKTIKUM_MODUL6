baris, kolom = map(int, input().split())
elemen = []

while len(elemen) < baris * kolom:
    elemen.extend(map(int, input().split()))

idx = 0
for i in range(baris):
    row = []
    for j in range(kolom):
        row.append(str(elemen[idx]))
        idx += 1
    print(" ".join(row))