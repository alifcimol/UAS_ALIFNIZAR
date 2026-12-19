"""Uji otomatis untuk src/rute_kurir.py (W2)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

FOLDER_UTAMA = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER_UTAMA / "src"))

import rute_kurir as rk  # noqa: E402


class UjiRuteKurir(unittest.TestCase):
    def test_jarak_dan_rute_kurir(self):
        graf, _, info = rk.muat_graf(rk.DATA_BAWAAN)
        jarak, asal, riwayat = rk.dijkstra(graf, info["sumber_awal"])
        harapan = {"K": 0, "A": 4, "B": 2, "T": 5, "M": 7, "W": 11, "S": 14}
        self.assertEqual(jarak, harapan)
        self.assertEqual(rk.bentuk_rute(asal, "S"), ["K", "B", "T", "M", "W", "S"])
        self.assertEqual(len(riwayat), 7)

    def test_sensitivitas_tutup_tm(self):
        graf, _, info = rk.muat_graf(rk.DATA_BAWAAN)
        graf_baru = rk.hapus_sisi(graf, "T", "M")
        jarak, asal, _ = rk.dijkstra(graf_baru, info["sumber_awal"])
        self.assertEqual(jarak["S"], 16)
        self.assertEqual(rk.bentuk_rute(asal, "S"), ["K", "B", "T", "W", "S"])

    def test_simpul_tak_terjangkau(self):
        graf = {"K": {"A": 2}, "A": {"K": 2}, "Z": {}}
        jarak, asal, _ = rk.dijkstra(graf, "K")
        self.assertEqual(jarak["Z"], float("inf"))
        self.assertEqual(rk.bentuk_rute(asal, "Z"), [])

    def test_bobot_negatif_ditolak(self):
        data = {
            "keterangan_simpul": {"K": "Awal", "A": "Tujuan"},
            "sisi": [["K", "A", -3]],
        }
        with tempfile.TemporaryDirectory() as folder:
            berkas = Path(folder) / "negatif.json"
            berkas.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                rk.muat_graf(berkas)

    def test_graf_kosong_dan_sumber_tidak_ada(self):
        with self.assertRaises(ValueError):
            rk.dijkstra({}, "K")
        with self.assertRaises(ValueError):
            rk.dijkstra({"K": {}}, "X")


if __name__ == "__main__":
    unittest.main()