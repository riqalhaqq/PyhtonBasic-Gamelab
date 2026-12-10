try:
    bilangan1 = int(input("masukkan bilangan pertama : "))
    bilangan2 = int(input("masukkan bilangan kedua : "))
    hasil = bilangan1 / bilangan2
except ValueError:
    print("Input data tidak valid")
except ZeroDivisionError:
    print("Tidak bisa membagi dengan nol")
else:
    print("Hasil pembagian:", hasil)
finally:
    print("Program pembagian selesai")