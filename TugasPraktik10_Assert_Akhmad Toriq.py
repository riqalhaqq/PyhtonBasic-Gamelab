def luas_segiempat(x0, y0, x1, y1):
    if x0 < x1 and y0 < y1:
        return (x1 - x0) * (y1 - y0)
    # jika koordinat tidak valid, tidak ada return -> otomatis None


segi4_1 = luas_segiempat(1, 2, 3, 4)   # valid  -> 4
segi4_2 = luas_segiempat(2, 4, 3, 3)   # tidak valid -> None
print(segi4_1 + segi4_2)               # TypeError: int + NoneType