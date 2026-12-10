import math

# Set (struktur data) berisi huruf vokal yang akan dicari
HURUF_VOKAL = {"a", "i", "u", "e", "o"}

GARIS = "=" * 50

MENU_UTAMA = (
    "1. Persegi Panjang",
    "2. Rata-rata Nilai",
    "3. Cek Bilangan ganjil atau genap",
    "4. Jumlah Huruf Vokal",
    "5. Keluar",
)


def tampilkan_menu():
    """Menampilkan judul dan daftar menu (dari tuple MENU_UTAMA) ke layar."""
    print(GARIS)
    print("Selamat Datang di Program Sederhana dengan Python")
    print(GARIS)
    print("Pilihlah Pilihan dibawah ini :")
    for opsi in MENU_UTAMA:
        print(opsi)


def input_angka(pesan, hanya_bulat=False, harus_positif=False):
    """Meminta input angka dari pengguna sampai input valid.

    hanya_bulat   : True -> input desimal (misal 2.5) langsung ditolak,
                    hasilnya bertipe int.
    harus_positif : True -> angka harus lebih dari 0.
    """
    while True:
        teks = input(pesan).strip()

        try:
            angka = float(teks)
        except ValueError:
            print("Input harus berupa angka. Silakan coba lagi.")
            continue
        if not math.isfinite(angka):
            print("Input harus berupa angka biasa. Silakan coba lagi.")
            continue

        if hanya_bulat and not angka.is_integer():
            print("Input harus bilangan bulat, tidak boleh desimal "
                  "(contoh: 5, bukan 5.5). Silakan coba lagi.")
            continue

        if harus_positif and angka <= 0:
            print("Input harus lebih besar dari 0. Silakan coba lagi.")
            continue

        return int(angka) if hanya_bulat else angka


def input_teks(pesan):
    """Meminta input teks sampai pengguna tidak mengosongkannya."""
    while True:
        teks = input(pesan)
        if teks.strip() == "":
            print("Teks tidak boleh kosong. Silakan coba lagi.")
        else:
            return teks


def input_ya_tidak(pesan):
    """Meminta konfirmasi [Y/N]. Hanya menerima huruf Y atau N.

    Mengembalikan True jika Y, False jika N.
    """
    while True:
        jawaban = input(pesan).strip().upper()
        if jawaban == "Y":
            return True
        elif jawaban == "N":
            return False
        else:
            print("Jawaban tidak valid. Ketik Y atau N saja.")


def format_angka(angka):
    """Menampilkan angka tanpa .0 jika angka bulat."""
    if angka == int(angka):
        return str(int(angka))
    return str(round(angka, 2))


def persegi_panjang():
    """Menghitung luas dan keliling persegi panjang."""
    print("\n--- Persegi Panjang ---")
    # Panjang dan lebar harus lebih dari 0
    panjang = input_angka("Masukkan panjang : ", harus_positif=True)
    lebar = input_angka("Masukkan lebar   : ", harus_positif=True)

    # Operator aritmatika untuk menghitung luas dan keliling
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)

    print("Luas     =", format_angka(luas))
    print("Keliling =", format_angka(keliling))

    return (f"Persegi Panjang (p={format_angka(panjang)}, l={format_angka(lebar)})"
            f" -> Luas={format_angka(luas)}, Keliling={format_angka(keliling)}")


def rata_rata_nilai():
    """Menghitung rata-rata dari beberapa nilai (disimpan dalam list)."""
    print("\n--- Rata-rata Nilai ---")
    # Banyak nilai harus bilangan bulat dan lebih dari 0
    jumlah = input_angka("Berapa banyak nilai yang ingin dimasukkan? ",
                         hanya_bulat=True, harus_positif=True)

    daftar_nilai = []  
    for i in range(1, jumlah + 1):
        nilai = input_angka(f"Masukkan nilai ke-{i} : ")
        daftar_nilai.append(nilai)

    rata_rata = sum(daftar_nilai) / len(daftar_nilai)
    print("Nilai tertinggi :", format_angka(max(daftar_nilai)))
    print("Nilai terendah  :", format_angka(min(daftar_nilai)))
    print("Rata-rata nilai :", format_angka(rata_rata))

    nilai_teks = ", ".join(format_angka(n) for n in daftar_nilai)
    return f"Rata-rata Nilai ({nilai_teks}) -> Rata-rata={format_angka(rata_rata)}"


def cek_ganjil_genap():
    """Mengecek apakah sebuah bilangan ganjil atau genap."""
    print("\n--- Cek Bilangan Ganjil atau Genap ---")
    # Ganjil/genap hanya berlaku untuk bilangan bulat (negatif dan 0 boleh)
    angka = input_angka("Masukkan sebuah bilangan bulat : ", hanya_bulat=True)

    # Operator modulus (%) untuk mencari sisa bagi
    if angka % 2 == 0:
        hasil = "GENAP"
    else:
        hasil = "GANJIL"
    print(f"Bilangan {angka} adalah bilangan {hasil}.")

    return f"Ganjil/Genap ({angka}) -> {hasil}"


def hitung_huruf_vokal():
    """Menghitung huruf alfabet, vokal, dan konsonan pada sebuah kalimat."""
    print("\n--- Jumlah Huruf Vokal ---")
    teks = input_teks("Masukkan sebuah kata/kalimat : ")

    # Pengolahan string: ubah ke huruf kecil agar tidak sensitif huruf besar/kecil
    teks_kecil = teks.lower()

    # dictionary untuk menyimpan jumlah tiap huruf vokal
    hitungan = {"a": 0, "i": 0, "u": 0, "e": 0, "o": 0}
    total_huruf = 0  # jumlah huruf alfabet murni (tanpa spasi/angka/tanda baca)

    for karakter in teks_kecil:
        if karakter.isalpha():          # hanya hitung huruf
            total_huruf += 1
            if karakter in HURUF_VOKAL:
                hitungan[karakter] += 1

    total_vokal = sum(hitungan.values())
    total_konsonan = total_huruf - total_vokal

    print(f"Teks                 : {teks.upper()}")
    print(f"Total huruf alfabet  : {total_huruf}")
    print(f"Jumlah huruf vokal   : {total_vokal}")
    for vokal, jumlah in hitungan.items():
        print(f"  Huruf '{vokal}' : {jumlah}")
    print(f"Jumlah huruf konsonan: {total_konsonan}")

    return (f"Huruf Vokal ('{teks}') -> Huruf={total_huruf}, "
            f"Vokal={total_vokal}, Konsonan={total_konsonan}")


def tampilkan_riwayat(riwayat):
    """Menampilkan semua ringkasan perhitungan selama sesi berlangsung."""
    print("\n" + GARIS)
    print("Riwayat Perhitungan Sesi Ini")
    print(GARIS)
    if len(riwayat) == 0:
        print("Belum ada perhitungan yang dilakukan.")
    else:
        for nomor, catatan in enumerate(riwayat, start=1):
            print(f"{nomor}. {catatan}")
    print(GARIS)


def main():
    """Fungsi utama: menjalankan menu berulang sampai pengguna memilih keluar."""
    riwayat = []  

    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan kamu: ").strip()

        if pilihan == "1":
            riwayat.append(persegi_panjang())
        elif pilihan == "2":
            riwayat.append(rata_rata_nilai())
        elif pilihan == "3":
            riwayat.append(cek_ganjil_genap())
        elif pilihan == "4":
            riwayat.append(hitung_huruf_vokal())
        elif pilihan == "5":
            # Konfirmasi keluar: hanya menerima Y atau N
            if input_ya_tidak("\nApakah kamu yakin ingin keluar? [Y/N] : "):
                tampilkan_riwayat(riwayat)
                print("Terima kasih sudah menggunakan program ini. Sampai jumpa!")
                break  
            print("Keluar dibatalkan. Kembali ke menu.\n")
            continue
        else:
            print("\nPilihan tidak valid. Silakan pilih angka 1 - 5.")

        input("\nTekan Enter untuk kembali ke menu...")
        print()



if __name__ == "__main__":
    main()