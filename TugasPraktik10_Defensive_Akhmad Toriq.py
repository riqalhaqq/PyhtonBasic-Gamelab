def luas_segiempat(x0, y0, x1, y1):
    for nilai in (x0, y0, x1, y1):
        if not isinstance(nilai, int):
            raise TypeError(f"Koordinat harus integer, bukan {type(nilai).__name__}")
    if not (x0 < x1 and y0 < y1):
        raise ValueError("Koordinat tidak valid: x0 < x1 dan y0 < y1")
    return (x1 - x0) * (y1 - y0)


if __name__ == "__main__":
    for data in [(1, 2, 3, 4), (2, 4, 3, 3), (1, 2, "3", 4)]:
        try:
            print(data, "->", luas_segiempat(*data))
        except (TypeError, ValueError) as e:
            print(data, "-> ERROR:", e)