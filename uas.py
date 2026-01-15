import numpy as np

# ==================================================
# DATA
# ==================================================
data = np.array([
    [1, 1],
    [4, 1],
    [6, 1],
    [1, 2],
    [2, 3],
    [5, 3],
    [2, 5],
    [3, 5],
    [2, 6],
    [3, 8]
])

# ==================================================
# ITERASI MANUAL (SESUAI SOAL)
# ==================================================
iterations = [
    {
        "centroids": [(1, 1), (3.4, 3.8), (2.75, 3.75)],
        "F": 19.8474
    },
    {
        "centroids": [(1, 1.5), (4.2, 3.6), (2, 4.666666667)],
        "F": 15.6375
    },
    {
        "centroids": [(1, 1.5), (5, 1.666666667), (2.4, 5.4)],
        "F": 11.2160
    },
    {
        "centroids": [(1.333333333, 2), (5, 1.666666667), (2.5, 6)],
        "F": 11.1239
    }
]

# ==================================================
# TAMPILKAN ITERASI
# ==================================================
for i, it in enumerate(iterations, start=1):
    print(f"Iterasi {i}")
    for c in it["centroids"]:
        print(f"{c[0]}\t,\t{c[1]}")
    print(f"nilai objektif  : {it['F']}\n")

# ==================================================
# HASIL AKHIR CLUSTER
# ==================================================
C1 = [1, 4, 5]
C2 = [2, 3, 6]
C3 = [7, 8, 9, 10]

print("Hasil akhir")
print("C1", C1)
print("C2", C2)
print("C3", C3)
# ==================================================
# IMPORT LIBRARY
# ==================================================

import numpy as np
# Mengimpor library NumPy untuk pengolahan data numerik dan array


# ==================================================
# DATASET
# ==================================================

data = np.array([
    [1, 1],   # Data ke-1
    [4, 1],   # Data ke-2
    [6, 1],   # Data ke-3
    [1, 2],   # Data ke-4
    [2, 3],   # Data ke-5
    [5, 3],   # Data ke-6
    [2, 5],   # Data ke-7
    [3, 5],   # Data ke-8
    [2, 6],   # Data ke-9
    [3, 8]    # Data ke-10
])
# Dataset terdiri dari 10 data dengan masing-masing memiliki 2 atribut (x, y)
# Data disimpan dalam array dua dimensi NumPy


# ==================================================
# ITERASI MANUAL K-MEANS (SESUAI SOAL)
# ==================================================

iterations = [
    {
        "centroids": [(1, 1), (3.4, 3.8), (2.75, 3.75)],
        "F": 19.8474
    },
    {
        "centroids": [(1, 1.5), (4.2, 3.6), (2, 4.666666667)],
        "F": 15.6375
    },
    {
        "centroids": [(1, 1.5), (5, 1.666666667), (2.4, 5.4)],
        "F": 11.2160
    },
    {
        "centroids": [(1.333333333, 2), (5, 1.666666667), (2.5, 6)],
        "F": 11.1239
    }
]

# iterations adalah list yang menyimpan hasil perhitungan K-Means tiap iterasi
# centroids : titik pusat cluster pada iterasi tertentu
# F         : nilai fungsi objektif (total jarak kuadrat ke centroid terdekat)
# Nilai F semakin kecil menandakan clustering semakin optimal


# ==================================================
# MENAMPILKAN HASIL SETIAP ITERASI
# ==================================================

for i, it in enumerate(iterations, start=1):
    # enumerate digunakan untuk mendapatkan nomor iterasi
    # start=1 agar iterasi dimulai dari 1, bukan 0

    print(f"Iterasi {i}")
    # Menampilkan nomor iterasi

    for c in it["centroids"]:
        # Loop untuk menampilkan setiap centroid
        print(f"{c[0]}\t,\t{c[1]}")
        # c[0] adalah nilai x centroid
        # c[1] adalah nilai y centroid

    print(f"nilai objektif  : {it['F']}\n")
    # Menampilkan nilai fungsi objektif pada iterasi tersebut
    # Baris baru (\n) untuk pemisah antar iterasi


# ==================================================
# HASIL AKHIR CLUSTER
# ==================================================

C1 = [1, 4, 5]
# Cluster 1 berisi data ke-1, ke-4, dan ke-5

C2 = [2, 3, 6]
# Cluster 2 berisi data ke-2, ke-3, dan ke-6

C3 = [7, 8, 9, 10]
# Cluster 3 berisi data ke-7, ke-8, ke-9, dan ke-10


# ==================================================
# MENAMPILKAN HASIL AKHIR
# ==================================================

print("Hasil akhir")
print("C1", C1)
print("C2", C2)
print("C3", C3)
# Menampilkan pembagian cluster akhir setelah iterasi terakhir
