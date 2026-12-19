"""Program rute tercepat kurir perumahan menggunakan algoritma Dijkstra (W2).

Membaca data graf dari data/rute_kurir.json, menjalankan Dijkstra, lalu
menampilkan tabel iterasi yang bisa dicocokkan langsung dengan hitung tangan.

Jalankan dari folder utama proyek:
    py src/rute_kurir.py
"""

import heapq
import json
from pathlib import Path

FOLDER_UTAMA = Path(__file__).resolve().parent.parent
DATA_BAWAAN = FOLDER_UTAMA / "data" / "rute_kurir.json"


def muat_graf(jalur_json):
    """Membaca file JSON dan mengembalikan (graf, keterangan_simpul, info)."""
    with open(jalur_json, encoding="utf-8") as berkas:
        data = json.load(berkas)

    keterangan = data.get("keterangan_simpul", {})
    graf = {simpul: {} for simpul in keterangan}

    for a, b, w in data["sisi"]:
        if w < 0:
            raise ValueError(f"Bobot negatif ({w}) pada sisi {a}-{b} tidak didukung Dijkstra.")
        graf.setdefault(a, {})[b] = w
        graf.setdefault(b, {})[a] = w

    info = {
        "nama": data.get("nama", ""),
        "satuan_bobot": data.get("satuan_bobot", "satuan"),
        "sumber_awal": data.get("sumber_awal", next(iter(graf), None)),
        "tujuan_utama": data.get("tujuan_utama", None),
    }
    return graf, keterangan, info


def dijkstra(graf, sumber):
    """Menjalankan algoritma Dijkstra dari simpul `sumber`."""
    if not graf:
        raise ValueError("Graf kosong: tidak ada simpul untuk dihitung.")
    if sumber not in graf:
        raise ValueError(f"Simpul sumber '{sumber}' tidak ditemukan di dalam graf.")

    jarak = {simpul: float("inf") for simpul in graf}
    jarak[sumber] = 0
    asal = {sumber: None}
    antrean = [(0, sumber)]
    sudah_dikunci = set()
    riwayat = []

    while antrean:
        waktu_saat_ini, u = heapq.heappop(antrean)

        if u in sudah_dikunci or waktu_saat_ini > jarak[u]:
            continue

        sudah_dikunci.add(u)
        pembaruan = []

        for v, bobot in sorted(graf[u].items()):
            if bobot < 0:
                raise ValueError(f"Bobot negatif ({bobot}) pada sisi {u}-{v} tidak didukung Dijkstra.")
            calon_waktu = waktu_saat_ini + bobot
            if calon_waktu < jarak[v]:
                jarak[v] = calon_waktu
                asal[v] = u
                heapq.heappush(antrean, (calon_waktu, v))
                pembaruan.append(f"{v}={calon_waktu}(via {u})")

        riwayat.append({
            "langkah": len(riwayat) + 1,
            "dikunci": u,
            "waktu_tetap": waktu_saat_ini,
            "pembaruan": pembaruan,
            "status_jarak": dict(jarak),
        })

    return jarak, asal, riwayat


def bentuk_rute(asal, tujuan):
    """Menelusuri rute dari sumber ke tujuan memakai catatan `asal`."""
    if tujuan not in asal:
        return []
    jalur = []
    titik = tujuan
    while titik is not None:
        jalur.append(titik)
        titik = asal[titik]
    return jalur[::-1]


def hapus_sisi(graf, a, b):
    """Membuat salinan graf tanpa jalan a-b (untuk uji sensitivitas)."""
    salinan = {simpul: dict(tetangga) for simpul, tetangga in graf.items()}
    if a in salinan:
        salinan[a].pop(b, None)
    if b in salinan:
        salinan[b].pop(a, None)
    return salinan


def format_nilai(nilai):
    """Mengubah float('inf') menjadi 'inf' agar tabel rapi."""
    return "inf" if nilai == float("inf") else str(nilai)


def cetak_tabel_iterasi(riwayat, urutan_simpul):
    """Mencetak tabel iterasi Dijkstra supaya cocok dengan hitung tangan."""
    header_simpul = " ".join(f"{s:>4}" for s in urutan_simpul)
    print("Tabel Iterasi Dijkstra:")
    print(f"{'No':>2} | {'Kunci':<5} | {'Waktu':>5} | {header_simpul} | Pembaruan")
    print("-" * (23 + 5 * len(urutan_simpul) + 34))
    for baris in riwayat:
        nilai_str = " ".join(f"{format_nilai(baris['status_jarak'][s]):>4}" for s in urutan_simpul)
        update_str = ", ".join(baris["pembaruan"]) if baris["pembaruan"] else "-"
        print(
            f"{baris['langkah']:>2} | {baris['dikunci']:<5} | {baris['waktu_tetap']:>5} "
            f"| {nilai_str} | {update_str}"
        )


def utama():
    graf, keterangan, info = muat_graf(DATA_BAWAAN)
    sumber = info["sumber_awal"]
    tujuan_utama = info["tujuan_utama"]
    satuan = info["satuan_bobot"]
    urutan_simpul = list(keterangan.keys()) if keterangan else sorted(graf.keys())

    jarak, asal, riwayat = dijkstra(graf, sumber)

    print(f"=== {info['nama']} ===")
    print(f"Jumlah simpul: {len(graf)} | Jumlah sisi: {sum(len(t) for t in graf.values()) // 2}")
    print(f"Titik awal   : {sumber} ({keterangan.get(sumber, sumber)}) | Satuan: {satuan}\n")

    cetak_tabel_iterasi(riwayat, urutan_simpul)

    print("\nRingkasan Waktu dan Rute Tercepat:")
    for s in urutan_simpul:
        nama_s = keterangan.get(s, s)
        if jarak[s] == float("inf"):
            print(f"  {s} ({nama_s:<22}): tak terjangkau")
        else:
            rute_str = " -> ".join(bentuk_rute(asal, s))
            print(f"  {s} ({nama_s:<22}): {jarak[s]:>2} {satuan} | {rute_str}")

    if tujuan_utama in graf:
        rute_utama = " -> ".join(bentuk_rute(asal, tujuan_utama))
        print(f"\nRute utama {sumber} ke {tujuan_utama}: {rute_utama} ({jarak[tujuan_utama]} {satuan})")

        graf_tanpa_tm = hapus_sisi(graf, "T", "M")
        jarak_tm, asal_tm, _ = dijkstra(graf_tanpa_tm, sumber)
        rute_tm = " -> ".join(bentuk_rute(asal_tm, tujuan_utama))
        print(f"Uji sensitivitas (jalan T-M ditutup): {rute_tm} ({jarak_tm[tujuan_utama]} {satuan})")


if __name__ == "__main__":
    utama()