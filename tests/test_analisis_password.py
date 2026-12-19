"""Uji otomatis untuk src/analisis_password.py (P2)."""
import sys
import unittest
from pathlib import Path

FOLDER_UTAMA = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER_UTAMA / "src"))

import analisis_password as ap  # noqa: E402


class UjiAnalisisPassword(unittest.TestCase):
    def test_ruang_kunci_pin_dan_huruf(self):
        self.assertEqual(ap.hitung_ruang_kunci(10, 4), 10_000)
        self.assertEqual(ap.hitung_ruang_kunci(26, 6), 308_915_776)

    def test_estimasi_detik_terburuk(self):
        self.assertEqual(ap.estimasi_detik_terburuk(10_000, 1_000), 10.0)
        self.assertAlmostEqual(ap.estimasi_detik_terburuk(10_000, 1_000_000_000), 1e-5)

    def test_format_waktu_berbagai_skala(self):
        self.assertEqual(ap.format_waktu(0.00001), "< 0.001 detik")
        self.assertEqual(ap.format_waktu(10), "10.00 detik")
        self.assertEqual(ap.format_waktu(120), "2.00 menit")
        self.assertEqual(ap.format_waktu(7200), "2.00 jam")

    def test_masukan_tidak_valid_ditolak(self):
        with self.assertRaises(ValueError):
            ap.hitung_ruang_kunci(0, 4)
        with self.assertRaises(ValueError):
            ap.hitung_ruang_kunci(10, 0)
        with self.assertRaises(ValueError):
            ap.estimasi_detik_terburuk(100, 0)
        with self.assertRaises(ValueError):
            ap.estimasi_detik_terburuk(-5, 100)


if __name__ == "__main__":
    unittest.main()