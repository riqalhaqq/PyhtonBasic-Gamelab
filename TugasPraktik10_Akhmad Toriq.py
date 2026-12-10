import logging
import traceback
import unittest


# ---------------------------------------------------------------
# 1. BUG AWAL (tanpa proteksi) -> TypeError
# ---------------------------------------------------------------
def luas_bug(x0, y0, x1, y1):
    if x0 < x1 and y0 < y1:
        return (x1 - x0) * (y1 - y0)
    # koordinat tidak valid -> tidak ada return -> None


def demo_bug():
    segi4_1 = luas_bug(1, 2, 3, 4)
    segi4_2 = luas_bug(2, 4, 3, 3)
    print(segi4_1 + segi4_2)      # TypeError: int + NoneType


# ---------------------------------------------------------------
# 2. ASSERTION -> AssertionError di sumber bug
# ---------------------------------------------------------------
def luas_segiempat(x0, y0, x1, y1):
    assert x0 < x1 and y0 < y1, "koordinat tidak valid"
    return (x1 - x0) * (y1 - y0)


def demo_assertion():
    segi4_1 = luas_segiempat(1, 2, 3, 4)
    segi4_2 = luas_segiempat(2, 4, 3, 3)   # AssertionError
    print(segi4_1 + segi4_2)


# ---------------------------------------------------------------
# 3. EXCEPTION HANDLING
# ---------------------------------------------------------------
def demo_exception_bug():
    """Try-except yang belum benar -> NameError (isi y1 dengan huruf)."""
    try:
        x0 = int(input("Koordinat x0:"))
        y0 = int(input("Koordinat y0:"))
        x1 = int(input("Koordinat x1:"))
        y1 = int(input("Koordinat y1:"))
    except ValueError:
        print("Koordinat harus integer")
    luas = luas_segiempat(x0, y0, x1, y1)  # NameError jika input gagal
    print("Luas:", luas)


def baca_integer(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Koordinat harus integer, coba lagi.")


def demo_exception_fix():
    """Versi benar: input diulang sampai valid, error ditangani."""
    x0 = baca_integer("Koordinat x0:")
    y0 = baca_integer("Koordinat y0:")
    x1 = baca_integer("Koordinat x1:")
    y1 = baca_integer("Koordinat y1:")
    try:
        print("Luas segiempat:", luas_segiempat(x0, y0, x1, y1))
    except AssertionError as e:
        print("Error:", e)
    finally:
        print("Program selesai.")


# ---------------------------------------------------------------
# 4. DEFENSIVE PROGRAMMING -> validasi tipe & nilai
# ---------------------------------------------------------------
def luas_aman(x0, y0, x1, y1):
    for nilai in (x0, y0, x1, y1):
        if not isinstance(nilai, int):
            raise TypeError(f"Koordinat harus integer, bukan {type(nilai).__name__}")
    if not (x0 < x1 and y0 < y1):
        raise ValueError("Koordinat tidak valid: x0 < x1 dan y0 < y1")
    return (x1 - x0) * (y1 - y0)


def demo_defensive():
    for data in [(1, 2, 3, 4), (2, 4, 3, 3), (1, 2, "3", 4)]:
        try:
            print(data, "->", luas_aman(*data))
        except (TypeError, ValueError) as e:
            print(data, "-> ERROR:", e)


# ---------------------------------------------------------------
# 5. TESTING (unittest)
# ---------------------------------------------------------------
class TestLuas(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(luas_aman(1, 2, 3, 4), 4)

    def test_tidak_valid(self):
        with self.assertRaises(ValueError):
            luas_aman(2, 4, 3, 3)

    def test_bukan_integer(self):
        with self.assertRaises(TypeError):
            luas_aman(1, 2, "3", 4)

    def test_negatif(self):
        self.assertEqual(luas_aman(-2, -2, 2, 2), 16)


def demo_testing():
    unittest.main(argv=["x"], exit=False, verbosity=2)


# ---------------------------------------------------------------
# 6. DEBUGGING (logging / pdb)
# ---------------------------------------------------------------
def rata_rata(data):
    logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")
    total = 0
    for angka in data:
        total += angka
        logging.debug("angka=%s, total sementara=%s", angka, total)
    hasil = total / (len(data) + 1)        # <-- BUG: seharusnya len(data)
    logging.debug("total=%s, jumlah=%s, hasil=%s", total, len(data), hasil)
    return hasil


def demo_debugging():
    import pdb; pdb.set_trace()
    print("Rata-rata:", rata_rata([80, 90, 100]), "(harusnya 90.0)")
    print("Perbaiki: ganti (len(data) + 1) menjadi len(data)")


# ---------------------------------------------------------------
# MENU
# ---------------------------------------------------------------
MENU = {
    "1": ("Bug awal (TypeError)", demo_bug),
    "2": ("Assertion (AssertionError)", demo_assertion),
    "3": ("Exception handling - versi bug (NameError)", demo_exception_bug),
    "4": ("Exception handling - versi benar", demo_exception_fix),
    "5": ("Defensive programming", demo_defensive),
    "6": ("Testing (unittest)", demo_testing),
    "7": ("Debugging (logging)", demo_debugging),
}

if __name__ == "__main__":
    while True:
        print("\n=== DEMO DEBUGGING ===")
        for k, (judul, _) in MENU.items():
            print(f"{k}. {judul}")
        print("0. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == "0":
            break
        if pilih not in MENU:
            print("Pilihan tidak ada.")
            continue
        print(f"\n--- {MENU[pilih][0]} ---")
        try:
            MENU[pilih][1]()
        except Exception:
            traceback.print_exc()   