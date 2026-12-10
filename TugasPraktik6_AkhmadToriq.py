print("=" * 60)
print("    Program Hitung Jumlah Kata dan Karakter dengan Python")
print("=" * 60)

input_kata = input("Masukkan Sebuah Kata: ")

jumlah_kata = len(input_kata.split())
jumlah_karakter = len(input_kata)
kata_dibalik = "".join(reversed(input_kata))

print(f"Jumlah Kata: {jumlah_kata}")
print(f"Jumlah Karakter: {jumlah_karakter}")
print(f"Jika dibalik akan menampilkan kata : {kata_dibalik}")
print("=" * 60)