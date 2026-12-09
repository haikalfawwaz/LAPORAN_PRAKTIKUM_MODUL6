kode = input().rstrip("\r\n")
pesan = input().rstrip("\r\n")

if len(kode) != len(pesan):
    print("Panjang kalimat berbeda, pesan palsu")
else:
    pola = []
    bintang = 0
    pagar = 0

    for k, p in zip(kode, pesan):
        if k == p:
            pola.append("*")
            bintang += 1
        else:
            pola.append("#")
            pagar += 1

    print("".join(pola))
    print(f"* = {bintang}")
    print(f"# = {pagar}")
    if bintang >= pagar:
        print("Pesan Asli")
    else:
        print("Pesan Palsu")