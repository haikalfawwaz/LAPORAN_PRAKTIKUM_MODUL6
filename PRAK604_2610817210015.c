#include <stdio.h>
#include <string.h>

void trim_newline(char *s) {
    size_t len = strlen(s);
    while (len > 0 && (s[len - 1] == '\n' || s[len - 1] == '\r')) {
        s[--len] = '\0';
    }
}

int main() {
    char kode[1005], pesan[1005];

    if (fgets(kode, sizeof(kode), stdin) == NULL) return 0;
    if (fgets(pesan, sizeof(pesan), stdin) == NULL) return 0;

    trim_newline(kode);
    trim_newline(pesan);

    size_t len_kode = strlen(kode);
    size_t len_pesan = strlen(pesan);

    if (len_kode != len_pesan) {
        printf("Panjang kalimat berbeda, pesan palsu\n");
        return 0;
    }

    char pola[1005];
    int bintang = 0, pagar = 0;

    for (size_t i = 0; i < len_kode; i++) {
        if (kode[i] == pesan[i]) {
            pola[i] = '*';
            bintang++;
        } else {
            pola[i] = '#';
            pagar++;
        }
    }
    pola[len_kode] = '\0';

    printf("%s\n", pola);
    printf("* = %d\n", bintang);
    printf("# = %d\n", pagar);
    if (bintang >= pagar) {
        printf("Pesan Asli\n");
    } else {
        printf("Pesan Palsu\n");
    }

    return 0;
}