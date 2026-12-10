def fungsi_total_nilai(var_harian, var_uts, var_uas):
    # Ubah input teks jadi angka lalu kali bobot: Harian 30%, UTS 30%, UAS 40%
    harian = int(var_harian) * 0.3
    uts = int(var_uts) * 0.3
    uas = int(var_uas) * 0.4
    return harian + uts + uas


def fungsi_cek_nilai(nilai):
    # Ubah nilai angka jadi huruf
    if nilai > 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    else:
        return "D"


def fungsi_nilai_ke():
    print("================================")
    print("Program Hitung Nilai dengan Fungsi")
    print("================================")

    total_nilai = 0

    # Ulangi 2 kali: Nilai Ke 1 dan Nilai Ke 2
    for i in range(1, 3):
        print(f"---------Nilai Ke {i} ---------")
        harian = input("Nilai Harian : ")
        uts = input("Nilai UTS : ")
        uas = input("Nilai UAS : ")
        total_nilai += fungsi_total_nilai(harian, uts, uas)

    # Di luar loop: hitung rata-rata dari 2 putaran lalu cek hurufnya
    rata_rata = total_nilai / 2
    huruf = fungsi_cek_nilai(rata_rata)

    print("---------Total Nilai ---------")
    print("Total nilai yang didapat :", rata_rata)
    print("Total nilai dalam huruf :", huruf)


fungsi_nilai_ke()