def luas_segiempat(x0, y0, x1, y1):
    return (x1 - x0) * (y1 - y0)


try:
    x0 = int(input("Koordinat x0:"))
    y0 = int(input("Koordinat y0:"))
    x1 = int(input("Koordinat x1:"))
    y1 = int(input("Koordinat y1:"))
except ValueError:
    print("Koordinat harus integer")

luas = luas_segiempat(x0, y0, x1, y1)   # NameError: name 'y1' is not defined
print("Luas segiempat:", luas)