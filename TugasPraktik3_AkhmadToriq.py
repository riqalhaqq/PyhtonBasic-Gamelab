# Program menghitung luas lingkaran berdasarkan input jari-jari
garis = "=" * 40
judul = "Program Hitung Luas Lingkaran dengan Python"

print(garis)
print(judul)
print(garis)

jari_jari = float(input("Masukkan jari-jari lingkaran (cm) : "))

phi = 3.14
luas = phi * (jari_jari ** 2)

print("Jari-Jari Lingkaran adalah : " + str(jari_jari) + " cm")
print("Luas Lingkaran adalah " + str(luas) + " cm2")
print(garis)