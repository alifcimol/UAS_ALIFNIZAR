"""Uji otomatis untuk src/pohon_biner.py (W1)."""
import sys
import unittest
from pathlib import Path

FOLDER_UTAMA = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER_UTAMA / "src"))

import pohon_biner as pb  # noqa: E402


class UjiPohonBiner(unittest.TestCase):
    def test_pohon_kosong(self):
        pohon = pb.PohonBiner()
        self.assertEqual(pohon.tinggi(), 0)
        self.assertEqual(pohon.jumlah_simpul(), 0)
        self.assertEqual(pohon.preorder(), [])
        self.assertEqual(pohon.inorder(), [])
        self.assertEqual(pohon.postorder(), [])

    def test_satu_simpul(self):
        pohon = pb.PohonBiner()
        pohon.sisip(50, "Kuliah")
        self.assertEqual(pohon.tinggi(), 1)
        self.assertEqual(pohon.jumlah_simpul(), 1)
        self.assertEqual(pohon.inorder(), [(50, "Kuliah")])

    def test_traversal_dan_tinggi_contoh(self):
        pohon = pb.buat_pohon_folder_contoh()
        self.assertEqual(pohon.jumlah_simpul(), 11)
        self.assertEqual(pohon.tinggi(), 4)
        self.assertEqual(
            [kode for kode, _ in pohon.preorder()],
            [50, 25, 15, 10, 20, 35, 30, 40, 75, 65, 85],
        )
        self.assertEqual(
            [kode for kode, _ in pohon.inorder()],
            [10, 15, 20, 25, 30, 35, 40, 50, 65, 75, 85],
        )
        self.assertEqual(
            [kode for kode, _ in pohon.postorder()],
            [10, 20, 15, 30, 40, 35, 25, 65, 85, 75, 50],
        )

    def test_kode_duplikat_ditolak(self):
        pohon = pb.PohonBiner()
        pohon.sisip(50, "Kuliah")
        with self.assertRaises(ValueError):
            pohon.sisip(50, "Duplikat")


if __name__ == "__main__":
    unittest.main()