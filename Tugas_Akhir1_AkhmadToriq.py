import logging
import unittest

GARIS = "=" * 60
HURUF_VOKAL = {"a", "i", "u", "e", "o"}  # set: huruf vokal

# Tuple: daftar menu utama (isinya tidak berubah)
MENU_UTAMA = (
    "1. Biodata",
    "2. Luas Lingkaran",
    "3. Persegi Panjang",
    "4. Rata-rata Nilai",
    "5. Cek Bilangan ganjil atau genap",
    "6. Jumlah Huruf Vokal",
    "7. Nilai Mata Pelajaran",
    "8. Bilangan habis dibagi 3 dan 5 [1-100]",
    "9. Hitung Jumlah Kata dan Karakter",
    "10. Data Siswa",
    "11. Hitung Nilai dengan Fungsi",
    "12. Pembagian Dua Bilangan",
    "13. Debugging dan Testing",
    "14. Konversi Suhu",
    "15. Keluar",
)


# ---------------------------------------------------------------------
# FUNGSI BANTU
# ---------------------------------------------------------------------
def judul(teks):
    """Mencetak judul dengan garis pembatas."""
    print("\n" + GARIS)
    print(teks.center(60))
    print(GARIS)


def input_angka(pesan):
    """Meminta angka (desimal) sampai pengguna mengisi dengan benar."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka. Silakan coba lagi.")


def input_bulat(pesan):
    """Meminta bilangan bulat sampai pengguna mengisi dengan benar."""
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input harus berupa bilangan bulat. Silakan coba lagi.")


def format_angka(angka):
    """Menampilkan angka tanpa .0 jika bilangan bulat."""
    if angka == int(angka):
        return str(int(angka))
    return str(round(angka, 2))


# ---------------------------------------------------------------------
# MENU 1 - BIODATA (Praktik 2)
# ---------------------------------------------------------------------
def menu_biodata():
    judul("Program Biodata Sederhana dengan Python")
    nama_lengkap = "Akhmad Toriq Al Haq"
    alamat = "Magelang, Jawa Tengah"
    hobi = "Mendaki gunung dan desain grafis"
    usia = 17

    print("Nama Lengkap :", nama_lengkap)
    print("Alamat       :", alamat)
    print("Hobi         :", hobi)
    print("Usia         :", usia)


# ---------------------------------------------------------------------
# MENU 2 - LUAS LINGKARAN (Praktik 3)
# ---------------------------------------------------------------------
def menu_luas_lingkaran():
    judul("Program Hitung Luas Lingkaran dengan Python")
    jari_jari = input_angka("Masukkan jari-jari lingkaran (cm) : ")
    phi = 3.14
    luas = phi * (jari_jari ** 2)
    print("Jari-Jari Lingkaran adalah : " + format_angka(jari_jari) + " cm")
    print("Luas Lingkaran adalah      : " + format_angka(luas) + " cm2")


# ---------------------------------------------------------------------
# MENU 3 - PERSEGI PANJANG
# ---------------------------------------------------------------------
def menu_persegi_panjang():
    judul("Persegi Panjang")
    panjang = input_angka("Masukkan panjang : ")
    lebar = input_angka("Masukkan lebar   : ")
    print("Luas     =", format_angka(panjang * lebar))
    print("Keliling =", format_angka(2 * (panjang + lebar)))


# ---------------------------------------------------------------------
# MENU 4 - RATA-RATA NILAI
# ---------------------------------------------------------------------
def menu_rata_rata():
    judul("Rata-rata Nilai")
    jumlah = input_bulat("Berapa banyak nilai yang ingin dimasukkan? ")
    if jumlah <= 0:
        print("Jumlah nilai harus lebih dari 0.")
        return

    daftar_nilai = []  # list untuk menyimpan semua nilai
    for i in range(1, jumlah + 1):
        daftar_nilai.append(input_angka(f"Masukkan nilai ke-{i} : "))

    print("Nilai tertinggi :", format_angka(max(daftar_nilai)))
    print("Nilai terendah  :", format_angka(min(daftar_nilai)))
    print("Rata-rata nilai :", format_angka(sum(daftar_nilai) / len(daftar_nilai)))


# ---------------------------------------------------------------------
# MENU 5 - GANJIL / GENAP
# ---------------------------------------------------------------------
def menu_ganjil_genap():
    judul("Cek Bilangan Ganjil atau Genap")
    angka = input_bulat("Masukkan sebuah bilangan bulat : ")
    if angka % 2 == 0:
        print(f"Bilangan {angka} adalah bilangan GENAP.")
    else:
        print(f"Bilangan {angka} adalah bilangan GANJIL.")


# ---------------------------------------------------------------------
# MENU 6 - HURUF VOKAL
# ---------------------------------------------------------------------
def menu_huruf_vokal():
    judul("Jumlah Huruf Vokal")
    teks = input("Masukkan sebuah kata/kalimat : ")

    # dictionary: jumlah tiap huruf vokal
    hitungan = {"a": 0, "i": 0, "u": 0, "e": 0, "o": 0}
    for huruf in teks.lower():
        if huruf in HURUF_VOKAL:
            hitungan[huruf] += 1

    print("Teks               :", teks.upper())
    print("Jumlah huruf vokal :", sum(hitungan.values()))
    for vokal, jumlah in hitungan.items():
        print(f"  Huruf '{vokal}' : {jumlah}")


# ---------------------------------------------------------------------
# MENU 7 - NILAI MATA PELAJARAN (Praktik 4)
# ---------------------------------------------------------------------
def menu_nilai_mapel():
    judul("Program Hitung Nilai Mata Pelajaran")
    nis = input("MASUKKAN NIS : ")
    nama_siswa = input("MASUKKAN NAMA SISWA : ")
    mata_pelajaran = input("MASUKKAN MATA PELAJARAN : ")
    nilai_absensi = input_angka("MASUKKAN NILAI ABSENSI : ")
    nilai_tugas = input_angka("MASUKKAN NILAI TUGAS : ")
    nilai_uts = input_angka("MASUKKAN NILAI UTS : ")
    nilai_uas = input_angka("MASUKKAN NILAI UAS : ")

    # Bobot: absensi 20%, tugas 25%, UTS 25%, UAS 30%
    nilai_akhir = (0.20 * nilai_absensi) + (0.25 * nilai_tugas) \
        + (0.25 * nilai_uts) + (0.30 * nilai_uas)

    if nilai_akhir >= 85:
        grade, keterangan = "A", "Lulus (Sangat Memuaskan)"
    elif nilai_akhir >= 75:
        grade, keterangan = "B", "Lulus (Baik)"
    elif nilai_akhir >= 65:
        grade, keterangan = "C", "Lulus (Cukup)"
    elif nilai_akhir >= 50:
        grade, keterangan = "D", "Tidak Lulus (Kurang)"
    else:
        grade, keterangan = "E", "Tidak Lulus (Sangat Kurang)"

    print("\n" + GARIS)
    print(f"NIS             : {nis}")
    print(f"NAMA SISWA      : {nama_siswa}")
    print(f"MATA PELAJARAN  : {mata_pelajaran}")
    print(f"NILAI AKHIR     : {nilai_akhir:.2f}")
    print(f"GRADE           : {grade}")
    print(f"KETERANGAN      : {keterangan}")
    print(GARIS)


# ---------------------------------------------------------------------
# MENU 8 - HABIS DIBAGI 3 DAN 5 (Praktik 5)
# ---------------------------------------------------------------------
def menu_habis_dibagi():
    judul("Hitung Bilangan habis dibagi 3 dan 5 [1-100]")
    banyak = 0
    jumlah = 0
    for idx, bil in enumerate(range(1, 101)):
        if bil % 3 == 0 and bil % 5 == 0:
            print(f"Bilangan pada index ke-{idx} habis dibagi 3 dan 5 adalah {bil}")
            banyak += 1
            jumlah += bil

    print(GARIS)
    print(f"Banyak bilangan yang habis dibagi 3 dan 5 : {banyak}")
    print(f"Jumlah semua bilangan tersebut            : {jumlah}")


# ---------------------------------------------------------------------
# MENU 9 - KATA DAN KARAKTER (Praktik 6)
# ---------------------------------------------------------------------
def menu_kata_karakter():
    judul("Hitung Jumlah Kata dan Karakter")
    teks = input("Masukkan sebuah kata/kalimat : ")
    print("Jumlah Kata     :", len(teks.split()))
    print("Jumlah Karakter :", len(teks))
    print("Jika dibalik    :", teks[::-1])


# ---------------------------------------------------------------------
# MENU 10 - DATA SISWA (Praktik 7)
# ---------------------------------------------------------------------
data_siswa = []     # list berisi dictionary tiap siswa
asal_unik = set()   # set: asal siswa tanpa duplikat


def menu_data_siswa():
    submenu = ("1. Masukan data siswa", "2. Tampilkan data siswa",
               "3. Hapus data siswa", "0. Kembali")
    judul("Data Siswa")
    while True:
        print()
        for item in submenu:
            print(item)
        pilihan = input("Masukan pilihan kamu : ").strip()

        if pilihan == "1":
            nis = input("Masukan NIS : ")
            nama = input("Masukan Nama Siswa : ")
            asal = input("Masukan asal : ")
            data_siswa.append({"nis": nis, "nama": nama, "asal": asal})
            asal_unik.add(asal)
            print("Data berhasil ditambahkan.")

        elif pilihan == "2":
            if not data_siswa:
                print("Belum ada data siswa.")
            else:
                print(f"\n{'NIS':<10}{'Nama Siswa':<20}{'Asal':<15}")
                for siswa in data_siswa:
                    print(f"{siswa['nis']:<10}{siswa['nama']:<20}{siswa['asal']:<15}")
                print("Asal unik :", ", ".join(sorted(asal_unik)))

        elif pilihan == "3":
            nis_hapus = input("Masukan NIS yang akan dihapus : ")
            ditemukan = False
            for i in range(len(data_siswa)):
                if data_siswa[i]["nis"] == nis_hapus:
                    del data_siswa[i]
                    ditemukan = True
                    print("Data berhasil dihapus.")
                    break
            if not ditemukan:
                print("NIS tidak ditemukan.")

        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")


# ---------------------------------------------------------------------
# MENU 11 - NILAI DENGAN FUNGSI (Praktik 8)
# ---------------------------------------------------------------------
def fungsi_total_nilai(harian, uts, uas):
    """Bobot: Harian 30%, UTS 30%, UAS 40%."""
    return (harian * 0.3) + (uts * 0.3) + (uas * 0.4)


def fungsi_cek_nilai(nilai):
    """Mengubah nilai angka menjadi huruf."""
    if nilai > 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    else:
        return "D"


def menu_nilai_fungsi():
    judul("Program Hitung Nilai dengan Fungsi")
    total_nilai = 0
    for i in range(1, 3):
        print(f"--------- Nilai Ke {i} ---------")
        harian = input_angka("Nilai Harian : ")
        uts = input_angka("Nilai UTS : ")
        uas = input_angka("Nilai UAS : ")
        total_nilai += fungsi_total_nilai(harian, uts, uas)

    rata_rata = total_nilai / 2
    print("--------- Total Nilai ---------")
    print("Total nilai yang didapat :", format_angka(rata_rata))
    print("Total nilai dalam huruf  :", fungsi_cek_nilai(rata_rata))


# ---------------------------------------------------------------------
# MENU 12 - PEMBAGIAN / EXCEPTION (Praktik 9)
# ---------------------------------------------------------------------
def menu_pembagian():
    judul("Pembagian Dua Bilangan")
    try:
        bilangan1 = int(input("Masukkan bilangan pertama : "))
        bilangan2 = int(input("Masukkan bilangan kedua : "))
        hasil = bilangan1 / bilangan2
    except ValueError:
        print("Input data tidak valid")
    except ZeroDivisionError:
        print("Tidak bisa membagi dengan nol")
    else:
        print("Hasil pembagian:", hasil)
    finally:
        print("Program pembagian selesai")


# ---------------------------------------------------------------------
# MENU 13 - DEBUGGING DAN TESTING (Praktik 10)
# ---------------------------------------------------------------------
def luas_bug(x0, y0, x1, y1):
    """Versi bug: jika koordinat tidak valid, fungsi mengembalikan None."""
    if x0 < x1 and y0 < y1:
        return (x1 - x0) * (y1 - y0)


def luas_assert(x0, y0, x1, y1):
    """Versi assertion: error muncul tepat di sumber masalah."""
    assert x0 < x1 and y0 < y1, "koordinat tidak valid"
    return (x1 - x0) * (y1 - y0)


def luas_aman(x0, y0, x1, y1):
    """Defensive programming: validasi tipe dan nilai."""
    for nilai in (x0, y0, x1, y1):
        if not isinstance(nilai, int):
            raise TypeError(f"Koordinat harus integer, bukan {type(nilai).__name__}")
    if not (x0 < x1 and y0 < y1):
        raise ValueError("Koordinat tidak valid: x0 < x1 dan y0 < y1")
    return (x1 - x0) * (y1 - y0)


def demo_bug():
    try:
        print(luas_bug(1, 2, 3, 4) + luas_bug(2, 4, 3, 3))
    except TypeError as e:
        print("TypeError:", e)


def demo_assertion():
    try:
        print(luas_assert(1, 2, 3, 4) + luas_assert(2, 4, 3, 3))
    except AssertionError as e:
        print("AssertionError:", e)


def demo_exception():
    x0 = input_bulat("Koordinat x0 : ")
    y0 = input_bulat("Koordinat y0 : ")
    x1 = input_bulat("Koordinat x1 : ")
    y1 = input_bulat("Koordinat y1 : ")
    try:
        print("Luas segiempat:", luas_assert(x0, y0, x1, y1))
    except AssertionError as e:
        print("Error:", e)
    finally:
        print("Program selesai.")


def demo_defensive():
    for data in [(1, 2, 3, 4), (2, 4, 3, 3), (1, 2, "3", 4)]:
        try:
            print(data, "->", luas_aman(*data))
        except (TypeError, ValueError) as e:
            print(data, "-> ERROR:", e)


class TestLuas(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(luas_aman(1, 2, 3, 4), 4)

    def test_tidak_valid(self):
        with self.assertRaises(ValueError):
            luas_aman(2, 4, 3, 3)

    def test_bukan_integer(self):
        with self.assertRaises(TypeError):
            luas_aman(1, 2, "3", 4)

    def test_negatif(self):
        self.assertEqual(luas_aman(-2, -2, 2, 2), 16)


def demo_testing():
    unittest.main(argv=["x"], exit=False, verbosity=2)


def rata_rata_bug(data):
    logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")
    total = 0
    for angka in data:
        total += angka
        logging.debug("angka=%s, total sementara=%s", angka, total)
    hasil = total / (len(data) + 1)   # BUG: seharusnya len(data)
    logging.debug("total=%s, jumlah=%s, hasil=%s", total, len(data), hasil)
    return hasil


def demo_debugging():
    print("Rata-rata:", rata_rata_bug([80, 90, 100]), "(harusnya 90.0)")
    print("Perbaikan: ganti (len(data) + 1) menjadi len(data)")


def menu_debugging():
    judul("Demo Debugging dan Testing")
    daftar = {
        "1": ("Bug awal (TypeError)", demo_bug),
        "2": ("Assertion (AssertionError)", demo_assertion),
        "3": ("Exception handling", demo_exception),
        "4": ("Defensive programming", demo_defensive),
        "5": ("Testing (unittest)", demo_testing),
        "6": ("Debugging (logging)", demo_debugging),
    }
    while True:
        print()
        for kode, (nama, _) in daftar.items():
            print(f"{kode}. {nama}")
        print("0. Kembali")
        pilihan = input("Pilih: ").strip()
        if pilihan == "0":
            break
        elif pilihan in daftar:
            print(f"\n--- {daftar[pilihan][0]} ---")
            daftar[pilihan][1]()
        else:
            print("Pilihan tidak ada.")


# ---------------------------------------------------------------------
# MENU 14 - KONVERSI SUHU (tambahan)
# ---------------------------------------------------------------------
def menu_konversi_suhu():
    judul("Konversi Suhu")
    celsius = input_angka("Masukkan suhu dalam Celsius : ")
    fahrenheit = (celsius * 9 / 5) + 32
    reamur = celsius * 4 / 5
    kelvin = celsius + 273.15
    print(f"Fahrenheit : {fahrenheit:.2f} F")
    print(f"Reamur     : {reamur:.2f} R")
    print(f"Kelvin     : {kelvin:.2f} K")


# ---------------------------------------------------------------------
# PROGRAM UTAMA
# ---------------------------------------------------------------------
# Dictionary: menghubungkan pilihan menu dengan fungsinya
AKSI = {
    "1": menu_biodata,
    "2": menu_luas_lingkaran,
    "3": menu_persegi_panjang,
    "4": menu_rata_rata,
    "5": menu_ganjil_genap,
    "6": menu_huruf_vokal,
    "7": menu_nilai_mapel,
    "8": menu_habis_dibagi,
    "9": menu_kata_karakter,
    "10": menu_data_siswa,
    "11": menu_nilai_fungsi,
    "12": menu_pembagian,
    "13": menu_debugging,
    "14": menu_konversi_suhu,
}


def main():
    """Menjalankan menu berulang sampai pengguna memilih Keluar."""
    while True:
        print("\n" + GARIS)
        print("Selamat Datang di Program Sederhana dengan Python")
        print(GARIS)
        print("Pilihlah Pilihan dibawah ini :")
        for item in MENU_UTAMA:
            print(item)

        pilihan = input("Masukkan pilihan kamu: ").strip()

        if pilihan == "15":
            print("\nTerima kasih sudah menggunakan program ini. Sampai jumpa!")
            break
        elif pilihan in AKSI:
            AKSI[pilihan]()
            input("\nTekan Enter untuk kembali ke menu...")
        else:
            print("\nPilihan tidak valid. Silakan pilih angka 1 - 15.")


if __name__ == "__main__":
    main()