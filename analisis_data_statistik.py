"""
PROGRAM ANALISIS DATA STATISTIK
================================
Program ini menghasilkan data numerik acak dan melakukan analisis statistik
termasuk perhitungan rata-rata, nilai maksimum/minimum, frekuensi, dan persentase.

Dibuat untuk memenuhi:
- CPMK062: Implementasi konsep pemrograman dasar
- CPMK083: Dokumentasi algoritma (flowchart, pseudocode)
- CPMK084: Penggunaan library Python
- CPMK043: Pelaporan proyek
"""

import random
import statistics
from collections import Counter


def generate_random_data(jumlah_data, nilai_min=1, nilai_max=100):
    """
    Fungsi untuk menghasilkan data numerik acak
    
    Parameter:
    - jumlah_data: jumlah data yang akan dihasilkan (1000-10000)
    - nilai_min: nilai minimum data (default: 1)
    - nilai_max: nilai maksimum data (default: 100)
    
    Return:
    - list berisi data numerik acak
    """
    data = []
    for i in range(jumlah_data):
        angka_acak = random.randint(nilai_min, nilai_max)
        data.append(angka_acak)
    return data


def hitung_rata_rata(data):
    """
    Fungsi untuk menghitung rata-rata (mean)
    
    Parameter:
    - data: list berisi data numerik
    
    Return:
    - nilai rata-rata
    """
    total = 0
    for nilai in data:
        total += nilai
    rata_rata = total / len(data)
    return rata_rata


def cari_nilai_maksimum(data):
    """
    Fungsi untuk mencari nilai maksimum
    
    Parameter:
    - data: list berisi data numerik
    
    Return:
    - nilai maksimum
    """
    nilai_max = data[0]
    for nilai in data:
        if nilai > nilai_max:
            nilai_max = nilai
    return nilai_max


def cari_nilai_minimum(data):
    """
    Fungsi untuk mencari nilai minimum
    
    Parameter:
    - data: list berisi data numerik
    
    Return:
    - nilai minimum
    """
    nilai_min = data[0]
    for nilai in data:
        if nilai < nilai_min:
            nilai_min = nilai
    return nilai_min


def hitung_frekuensi(data, nilai_dicari):
    """
    Fungsi untuk menghitung frekuensi kemunculan nilai tertentu
    
    Parameter:
    - data: list berisi data numerik
    - nilai_dicari: nilai yang ingin dihitung frekuensinya
    
    Return:
    - jumlah kemunculan nilai
    """
    frekuensi = 0
    for nilai in data:
        if nilai == nilai_dicari:
            frekuensi += 1
    return frekuensi


def hitung_data_diatas_rata_rata(data, rata_rata):
    """
    Fungsi untuk menghitung jumlah dan persentase data di atas rata-rata
    
    Parameter:
    - data: list berisi data numerik
    - rata_rata: nilai rata-rata data
    
    Return:
    - tuple (jumlah, persentase)
    """
    jumlah_diatas = 0
    for nilai in data:
        if nilai > rata_rata:
            jumlah_diatas += 1
    
    persentase = (jumlah_diatas / len(data)) * 100
    return jumlah_diatas, persentase


def tampilkan_distribusi_frekuensi(data, top_n=10):
    """
    Fungsi untuk menampilkan distribusi frekuensi nilai
    
    Parameter:
    - data: list berisi data numerik
    - top_n: jumlah nilai teratas yang ditampilkan
    """
    counter = Counter(data)
    print(f"\n{'='*60}")
    print(f"DISTRIBUSI FREKUENSI (Top {top_n} Nilai Paling Sering Muncul)")
    print(f"{'='*60}")
    print(f"{'Nilai':<10} {'Frekuensi':<15} {'Persentase':<15}")
    print(f"{'-'*60}")
    
    for nilai, frekuensi in counter.most_common(top_n):
        persentase = (frekuensi / len(data)) * 100
        print(f"{nilai:<10} {frekuensi:<15} {persentase:.2f}%")


def main():
    """
    Fungsi utama program
    """
    print("="*60)
    print("PROGRAM ANALISIS DATA STATISTIK")
    print("="*60)
    
    # Input jumlah data dari user
    while True:
        try:
            jumlah_data = int(input("\nMasukkan jumlah data (1000-10000): "))
            if 1000 <= jumlah_data <= 10000:
                break
            else:
                print("Error: Jumlah data harus antara 1000-10000!")
        except ValueError:
            print("Error: Masukkan angka yang valid!")
    
    # Input range nilai
    print("\nMasukkan range nilai data:")
    while True:
        try:
            nilai_min = int(input("Nilai minimum (default: 1): ") or "1")
            nilai_max = int(input("Nilai maksimum (default: 100): ") or "100")
            if nilai_min < nilai_max:
                break
            else:
                print("Error: Nilai minimum harus lebih kecil dari maksimum!")
        except ValueError:
            print("Error: Masukkan angka yang valid!")
    
    # Generate data acak
    print(f"\nMenghasilkan {jumlah_data} data acak...")
    data = generate_random_data(jumlah_data, nilai_min, nilai_max)
    print("Data berhasil dihasilkan!")
    
    # Tampilkan sample data
    print(f"\nSample data (10 pertama): {data[:10]}")
    print(f"Sample data (10 terakhir): {data[-10:]}")
    
    # Hitung statistik
    print("\n" + "="*60)
    print("HASIL ANALISIS STATISTIK")
    print("="*60)
    
    # 1. Rata-rata
    rata_rata = hitung_rata_rata(data)
    print(f"\n1. RATA-RATA (MEAN)")
    print(f"   Nilai: {rata_rata:.2f}")
    
    # Verifikasi dengan library statistics
    rata_rata_lib = statistics.mean(data)
    print(f"   Verifikasi (statistics.mean): {rata_rata_lib:.2f}")
    
    # 2. Nilai Maksimum dan Minimum
    nilai_max = cari_nilai_maksimum(data)
    nilai_min = cari_nilai_minimum(data)
    print(f"\n2. NILAI MAKSIMUM DAN MINIMUM")
    print(f"   Maksimum: {nilai_max}")
    print(f"   Minimum: {nilai_min}")
    print(f"   Range: {nilai_max - nilai_min}")
    
    # 3. Frekuensi nilai tertentu
    print(f"\n3. FREKUENSI KEMUNCULAN NILAI TERTENTU")
    while True:
        try:
            nilai_dicari = int(input(f"   Masukkan nilai yang ingin dicari ({nilai_min}-{nilai_max}): "))
            if nilai_min <= nilai_dicari <= nilai_max:
                break
            else:
                print(f"   Error: Nilai harus antara {nilai_min}-{nilai_max}!")
        except ValueError:
            print("   Error: Masukkan angka yang valid!")
    
    frekuensi = hitung_frekuensi(data, nilai_dicari)
    persentase_frekuensi = (frekuensi / len(data)) * 100
    print(f"   Nilai {nilai_dicari} muncul sebanyak: {frekuensi} kali")
    print(f"   Persentase: {persentase_frekuensi:.2f}%")
    
    # 4. Data di atas rata-rata
    jumlah_diatas, persentase_diatas = hitung_data_diatas_rata_rata(data, rata_rata)
    print(f"\n4. DATA DI ATAS RATA-RATA")
    print(f"   Jumlah data > {rata_rata:.2f}: {jumlah_diatas} data")
    print(f"   Persentase: {persentase_diatas:.2f}%")
    print(f"   Jumlah data <= {rata_rata:.2f}: {len(data) - jumlah_diatas} data")
    print(f"   Persentase: {100 - persentase_diatas:.2f}%")
    
    # 5. Distribusi frekuensi
    tampilkan_distribusi_frekuensi(data, top_n=10)
    
    # Statistik tambahan
    print(f"\n{'='*60}")
    print("STATISTIK TAMBAHAN")
    print(f"{'='*60}")
    print(f"Median: {statistics.median(data):.2f}")
    print(f"Modus: {statistics.mode(data)}")
    print(f"Standar Deviasi: {statistics.stdev(data):.2f}")
    print(f"Varians: {statistics.variance(data):.2f}")
    
    print("\n" + "="*60)
    print("PROGRAM SELESAI")
    print("="*60)


if __name__ == "__main__":
    main()
