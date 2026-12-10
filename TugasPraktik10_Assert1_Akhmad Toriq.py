def luas_segiempat(x0, y0, x1, y1):
    assert x0 < x1 and y0 < y1, "koordinat tidak valid"
    return (x1 - x0) * (y1 - y0)


segi4_1 = luas_segiempat(1, 2, 3, 4)   # valid
segi4_2 = luas_segiempat(2, 4, 3, 3)   # AssertionError: koordinat tidak valid
print(segi4_1 + segi4_2)