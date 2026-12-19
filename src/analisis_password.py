"""Penganalisis kekuatan kata sandi berdasarkan ruang kunci (P2).

Menghitung jumlah kemungkinan kombinasi (ruang kunci = ukuran_alfabet ** panjang)
dan perkiraan waktu tebak terburuk untuk beberapa kebijakan sandi sintetis.
Tidak menggunakan kata sandi asli.

Jalankan dari folder utama proyek:
    py src/analisis_sandi.py
"""

# Asumsi kecepatan tebakan (diberi label jelas sesuai panduan tugas)
KECEPATAN_ONLINE = 1_000           # tebakan/detik (mis. login web dibatasi)
KECEPATAN_OFFLINE = 1_000_000_000  # tebakan/detik (1 miliar/detik, komputer cepat)

# Kumpulan kebijakan sandi sintetis: (nama kebijakan, ukuran alfabet, panjang)
KEBIJAKAN_CONTOH = [
    ("PIN 4 angka", 10, 4),
    ("6 huruf kecil", 26, 6),
    ("8 huruf kecil + angka", 36, 8),
    ("10 huruf kecil/besar + angka", 62, 10),
    ("12 huruf lengkap + simbol", 94, 12),
]


def hitung_ruang_kunci(ukuran_alfabet, panjang):
    """Menghitung total kemungkinan sandi: ukuran_alfabet pangkat panjang."""
    if ukuran_alfabet <= 0:
        raise ValueError("Ukuran alfabet harus lebih dari 0.")
    if panjang <= 0:
        raise ValueError("Panjang sandi harus lebih dari 0.")
    return ukuran_alfabet ** panjang


def estimasi_detik_terburuk(ruang_kunci, tebakan_per_detik):
    """Menghitung waktu tebak terburuk (detik) = ruang_kunci / kecepatan."""
    if ruang_kunci < 0:
        raise ValueError("Ruang kunci tidak boleh negatif.")
    if tebakan_per_detik <= 0:
        raise ValueError("Kecepatan tebakan harus lebih dari 0.")
    return ruang_kunci / tebakan_per_detik


def format_waktu(detik):
    """Mengubah angka detik menjadi satuan waktu yang mudah dibaca."""
    if detik < 0.001:
        return "< 0.001 detik"
    if detik < 1:
        return f"{detik:.4f} detik"
    if detik < 60:
        return f"{detik:.2f} detik"
    menit = detik / 60
    if menit < 60:
        return f"{menit:.2f} menit"
    jam = menit / 60
    if jam < 24:
        return f"{jam:.2f} jam"
    hari = jam / 24
    if hari < 365:
        return f"{hari:.2f} hari"
    tahun = hari / 365
    if tahun < 1_000_000:
        return f"{tahun:,.2f} tahun"
    return f"{tahun:.2e} tahun"


def analisis_kebijakan(daftar_kebijakan, tebakan_per_detik):
    """Menghasilkan daftar dictionary hasil analisis untuk tiap kebijakan."""
    hasil = []
    for nama, alfabet, panjang in daftar_kebijakan:
        ruang = hitung_ruang_kunci(alfabet, panjang)
        detik = estimasi_detik_terburuk(ruang, tebakan_per_detik)
        hasil.append({
            "nama": nama,
            "ukuran_alfabet": alfabet,
            "panjang": panjang,
            "ruang_kunci": ruang,
            "detik_terburuk": detik,
        })
    return hasil


def cetak_tabel(judul, daftar_hasil):
    """Mencetak hasil analisis dalam bentuk tabel rapi."""
    print(f"\n{judul}")
    print(f"{'Kebijakan':<30} | {'Alf':>3} | {'Pjg':>3} | {'Ruang Kunci':>16} | {'Waktu Terburuk'}")
    print("-" * 88)
    for baris in daftar_hasil:
        ruang_str = (
            f"{baris['ruang_kunci']:,}"
            if baris["ruang_kunci"] < 10**12
            else f"{baris['ruang_kunci']:.2e}"
        )
        print(
            f"{baris['nama']:<30} | {baris['ukuran_alfabet']:>3} | {baris['panjang']:>3} "
            f"| {ruang_str:>16} | {format_waktu(baris['detik_terburuk'])}"
        )


def utama():
    print("=== Penganalisis Kekuatan Kata Sandi (Kebijakan Sintetis) ===")
    print("Catatan: Semua angka adalah waktu tebak terburuk (semua kombinasi dicoba).")
    print("Ukuran alfabet: angka=10, kecil=26, kecil+angka=36, kecil+besar+angka=62, +simbol=94.")

    hasil_online = analisis_kebijakan(KEBIJAKAN_CONTOH, KECEPATAN_ONLINE)
    cetak_tabel(
        f"Asumsi A — Serangan online dibatasi ({KECEPATAN_ONLINE:,} tebakan/detik):",
        hasil_online,
    )

    hasil_offline = analisis_kebijakan(KEBIJAKAN_CONTOH, KECEPATAN_OFFLINE)
    cetak_tabel(
        f"Asumsi B — Serangan offline cepat ({KECEPATAN_OFFLINE:,} tebakan/detik):",
        hasil_offline,
    )


if __name__ == "__main__":
    utama()