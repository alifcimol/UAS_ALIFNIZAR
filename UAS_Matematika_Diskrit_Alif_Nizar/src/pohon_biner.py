"""Pohon biner (BST) untuk menyusun hierarki kode folder proyek kuliah.

Konvensi tinggi pohon: dihitung berdasarkan jumlah tingkat (simpul) dari
akar sampai daun terjauh, sehingga pohon kosong = 0 dan 1 simpul = 1.

Jalankan dari folder utama proyek:
    py src/pohon_biner.py
"""


class Simpul:
    """Satu simpul folder dengan kode angka, nama, cabang kiri dan kanan."""

    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.kiri = None
        self.kanan = None


class PohonBiner:
    """Binary Search Tree (BST): kode kecil ke kiri, kode besar ke kanan."""

    def __init__(self):
        self.akar = None

    def sisip(self, kode, nama):
        """Menambahkan folder baru sesuai urutan kode angka."""
        if self.akar is None:
            self.akar = Simpul(kode, nama)
            return
        self._sisip_ke(self.akar, kode, nama)

    def _sisip_ke(self, saat_ini, kode, nama):
        if kode < saat_ini.kode:
            if saat_ini.kiri is None:
                saat_ini.kiri = Simpul(kode, nama)
            else:
                self._sisip_ke(saat_ini.kiri, kode, nama)
        elif kode > saat_ini.kode:
            if saat_ini.kanan is None:
                saat_ini.kanan = Simpul(kode, nama)
            else:
                self._sisip_ke(saat_ini.kanan, kode, nama)
        else:
            raise ValueError(f"Kode folder {kode} sudah ada di dalam pohon.")

    def preorder(self):
        """Urutan baca: Akar -> Kiri -> Kanan."""
        hasil = []
        self._preorder(self.akar, hasil)
        return hasil

    def _preorder(self, simpul, hasil):
        if simpul is None:
            return
        hasil.append((simpul.kode, simpul.nama))
        self._preorder(simpul.kiri, hasil)
        self._preorder(simpul.kanan, hasil)

    def inorder(self):
        """Urutan baca: Kiri -> Akar -> Kanan (otomatis urut naik)."""
        hasil = []
        self._inorder(self.akar, hasil)
        return hasil

    def _inorder(self, simpul, hasil):
        if simpul is None:
            return
        self._inorder(simpul.kiri, hasil)
        hasil.append((simpul.kode, simpul.nama))
        self._inorder(simpul.kanan, hasil)

    def postorder(self):
        """Urutan baca: Kiri -> Kanan -> Akar."""
        hasil = []
        self._postorder(self.akar, hasil)
        return hasil

    def _postorder(self, simpul, hasil):
        if simpul is None:
            return
        self._postorder(simpul.kiri, hasil)
        self._postorder(simpul.kanan, hasil)
        hasil.append((simpul.kode, simpul.nama))

    def tinggi(self):
        """Mengembalikan tinggi pohon (0 bila kosong, 1 bila hanya akar)."""
        return self._tinggi(self.akar)

    def _tinggi(self, simpul):
        if simpul is None:
            return 0
        return 1 + max(self._tinggi(simpul.kiri), self._tinggi(simpul.kanan))

    def jumlah_simpul(self):
        """Menghitung total simpul (folder) di dalam pohon."""
        return len(self.inorder())


def buat_pohon_folder_contoh():
    """Membuat pohon contoh berisi 11 folder proyek kuliah (data sintetis)."""
    data_folder = [
        (50, "Kuliah"),
        (25, "Matematika_Diskrit"),
        (75, "Algoritma"),
        (15, "Materi"),
        (35, "Tugas"),
        (65, "Praktikum"),
        (85, "Proyek"),
        (10, "Slide_PDF"),
        (20, "Catatan"),
        (30, "Latihan"),
        (40, "UAS"),
    ]
    pohon = PohonBiner()
    for kode, nama in data_folder:
        pohon.sisip(kode, nama)
    return pohon


def format_hasil(daftar):
    """Mengubah daftar (kode, nama) menjadi teks yang mudah dibaca."""
    return " -> ".join(f"{kode}({nama})" for kode, nama in daftar)


def utama():
    pohon = buat_pohon_folder_contoh()
    print("Hierarki Kode Folder Proyek Kuliah (Pohon Biner / BST)")
    print(f"Jumlah simpul : {pohon.jumlah_simpul()}")
    print(f"Tinggi pohon  : {pohon.tinggi()} tingkat (pohon kosong = 0)")
    print()
    print("Preorder  (Akar -> Kiri -> Kanan):")
    print("  " + format_hasil(pohon.preorder()))
    print("Inorder   (Kiri -> Akar -> Kanan):")
    print("  " + format_hasil(pohon.inorder()))
    print("Postorder (Kiri -> Kanan -> Akar):")
    print("  " + format_hasil(pohon.postorder()))


if __name__ == "__main__":
    utama()