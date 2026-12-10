# test_luas.py
# TESTING dengan unittest. Jalankan: python test_luas.py
import unittest
from defensive import luas_segiempat


class TestLuasSegiempat(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(luas_segiempat(1, 2, 3, 4), 4)

    def test_nol_luas_tidak_valid(self):
        with self.assertRaises(ValueError):
            luas_segiempat(2, 4, 3, 3)

    def test_bukan_integer(self):
        with self.assertRaises(TypeError):
            luas_segiempat(1, 2, "3", 4)

    def test_koordinat_negatif(self):
        self.assertEqual(luas_segiempat(-2, -2, 2, 2), 16)


if __name__ == "__main__":
    unittest.main()