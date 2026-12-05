
# ============================================
# PROGRAM UTAMA: Sistem Nilai Mahasiswa
# NAMA: Argian Permana Shidieq
# NIM: 552010126009
# ============================================

# Import semua fungsi dari modul utils.py
from utils import (
    input_data_mahasiswa,
    hitung_rata_rata,
    status_lulus,
    cari_tertinggi_terendah,
    tampilkan_semua
)

# Fungsi utama: mengatur alur program (input, proses, output)
def main():
    data_mahasiswa = []
    print("=== SISTEM NILAI MAHASISWA ===")
    jumlah = int(input("Masukkan jumlah mahasiswa: "))

    for i in range(jumlah):
        print(f"\n--- Mahasiswa ke-{i+1} ---")
        data = input_data_mahasiswa()
        data_mahasiswa.append(data)

    tampilkan_semua(data_mahasiswa)

    tertinggi, terendah = cari_tertinggi_terendah(data_mahasiswa)
    print(f"\nNilai Tertinggi: {tertinggi['nama']} (Rata-rata: {hitung_rata_rata(tertinggi['nilai']):.2f})")
    print(f"Nilai Terendah : {terendah['nama']} (Rata-rata: {hitung_rata_rata(terendah['nilai']):.2f})")

# Menjalankan fungsi main() jika file dijalankan langsung
if __name__ == "__main__":
    main()
