def luas_segiempat(x0, y0, x1, y1):
    assert x0 < x1 and y0 < y1, "koordinat tidak valid"
    return (x1 - x0) * (y1 - y0)


def baca_integer(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError: #Diulang ulang hingga input yang di masukan benar
            print("Koordinat harus integer, coba lagi.") 


x0 = baca_integer("Koordinat x0:")
y0 = baca_integer("Koordinat y0:")
x1 = baca_integer("Koordinat x1:")
y1 = baca_integer("Koordinat y1:")

try:
    luas = luas_segiempat(x0, y0, x1, y1)
    print("Luas segiempat:", luas)
except AssertionError as e:
    print("Error:", e) 
finally:
    print("Program selesai.")