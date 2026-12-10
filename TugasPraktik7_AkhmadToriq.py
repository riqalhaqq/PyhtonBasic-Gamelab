menu = ("1. Masukan data siswa", "2. Tampilkan data siswa", "3. Hapus data siswa", "0. Keluar")
data_siswa = []
asal_unik = set()

while True:
    print()
    for item in menu:
        print(item)
    print("========================")

    pilihan = input("Masukan pilihan kamu : ")

    if pilihan == "1":
        print()
        input_nis = input("Masukan NIS : ")
        input_nama = input("Masukan Nama Siswa : ")
        input_asal = input("Masukan asal : ")

        data_siswa.append({
            "nis": input_nis,
            "nama": input_nama,
            "asal": input_asal,
        })
        asal_unik.add(input_asal)

    elif pilihan == "2":
        print()
        print("NIS     Nama Siswa      Asal")
        for siswa in data_siswa:
            print(f"{siswa['nis']}    {siswa['nama']}    {siswa['asal']}")
        print("Asal unik:", asal_unik)

    elif pilihan == "3":
        nis_hapus = input("Masukan NIS yang akan dihapus : ")
        for i in range(len(data_siswa)):
            if data_siswa[i]["nis"] == nis_hapus:
                del data_siswa[i]
                print("Data berhasil dihapus.")
                break

    elif pilihan == "0":
        break