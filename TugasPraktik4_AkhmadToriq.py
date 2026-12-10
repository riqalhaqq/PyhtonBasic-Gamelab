nis = input("MASUKKAN NIS : ")
nama_siswa = input("MASUKKAN NAMA SISWA : ")
mata_pelajaran = input("MASUKKAN MATA PELAJARAN : ")
nilai_absensi = float(input("MASUKKAN NILAI ABSENSI : "))
nilai_tugas = float(input("MASUKKAN NILAI TUGAS : "))
nilai_uts = float(input("MASUKKAN NILAI UTS : "))
nilai_uas = float(input("MASUKKAN NILAI UAS : "))

nilai_akhir = (0.20 * nilai_absensi) + (0.25 * nilai_tugas) + (0.25 * nilai_uts) + (0.30 * nilai_uas)

if nilai_akhir >= 85:
    grade = "A"
    keterangan = "Lulus (Sangat Memuaskan)"
elif nilai_akhir >= 75:
    grade = "B"
    keterangan = "Lulus (Baik)"
elif nilai_akhir >= 65:
    grade = "C"
    keterangan = "Lulus (Cukup)"
elif nilai_akhir >= 50:
    grade = "D"
    keterangan = "Tidak Lulus (Kurang)"
else:
    grade = "E"
    keterangan = "Tidak Lulus (Sangat Kurang)"

print("\n" + "=" * 60)
print("       Program Hitung Nilai Mata Pelajaran dengan Python")
print("=" * 60)
print(f"NIS             : {nis}")
print(f"NAMA SISWA      : {nama_siswa}")
print(f"MATA PELAJARAN  : {mata_pelajaran}")
print(f"NILAI AKHIR     : {nilai_akhir:.2f}")
print(f"GRADE           : {grade}")
print(f"KETERANGAN      : {keterangan}")
print("=" * 60)