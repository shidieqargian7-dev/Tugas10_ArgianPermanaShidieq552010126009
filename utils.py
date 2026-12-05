
# ============================================
# MODUL: utils.py
# NAMA: Argian Permana Shidieq
# NIM: 552010126009
# ============================================

# Fungsi 1: Menginput nama dan 3 nilai mahasiswa dari keyboard
def input_data_mahasiswa():
    nama = input("Masukkan nama mahasiswa: ")
    nilai = []
    for i in range(3):
        n = float(input(f"Masukkan nilai ke-{i+1}: "))
        nilai.append(n)
    return {"nama": nama, "nilai": nilai}

# Fungsi 2: Menghitung rata-rata nilai (total dibagi jumlah)
def hitung_rata_rata(nilai):
    return sum(nilai) / len(nilai)

# Fungsi 3: Menentukan status Lulus jika rata-rata >= 60
def status_lulus(rata_rata, batas_lulus=60):
    if rata_rata >= batas_lulus:
        return "Lulus"
    else:
        return "Tidak Lulus"

# Fungsi 4: Mencari mahasiswa dengan nilai tertinggi dan terendah
def cari_tertinggi_terendah(data_mahasiswa):
    tertinggi = max(data_mahasiswa, key=lambda m: hitung_rata_rata(m["nilai"]))
    terendah = min(data_mahasiswa, key=lambda m: hitung_rata_rata(m["nilai"]))
    return tertinggi, terendah

# Fungsi 5: Menampilkan tabel data semua mahasiswa
def tampilkan_semua(data_mahasiswa):
    print("\n" + "="*50)
    print(f"{'Nama':<15} {'Nilai':<20} {'Rata-rata':<10} {'Status'}")
    print("="*50)
    for m in data_mahasiswa:
        rata = hitung_rata_rata(m["nilai"])
        status = status_lulus(rata)
        nilai_str = ", ".join(str(n) for n in m["nilai"])
        print(f"{m['nama']:<15} {nilai_str:<20} {rata:<10.2f} {status}")
    print("="*50)
