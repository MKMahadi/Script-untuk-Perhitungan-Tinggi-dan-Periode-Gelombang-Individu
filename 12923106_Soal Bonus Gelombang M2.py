# ==========================================
# PENGOLAHAN DATA GELOMBANG INDIVIDUAL (Python Version)
# Mohammad Khalif Mahadi - 12923106
# ==========================================

import pandas as pd
import numpy as np

# ------------------------------------------
# 1. Membaca data dari Excel
# ------------------------------------------
# Pastikan file dan sheet sesuai dengan data kamu
file_path = 'Lembar_Pengolahan_Data.xlsx'
sheet_name = 'Raw Data'

# Ambil kolom waktu (B2:B525) dan elevasi (F2:F525)
t = pd.read_excel(file_path, sheet_name=sheet_name, usecols="B", skiprows=1, nrows=524).squeeze()
y = pd.read_excel(file_path, sheet_name=sheet_name, usecols="F", skiprows=1, nrows=524).squeeze()

# Gabungkan jadi satu array 2 kolom [t, y]
D = np.column_stack((t, y))

# ------------------------------------------
# 2. Normalisasi elevasi (kurangi nilai rata-rata)
# ------------------------------------------
D[:, 1] = D[:, 1] - np.mean(D[:, 1])

# ------------------------------------------
# 3. Deteksi titik potong nol (zero-crossing)
# ------------------------------------------
sign_change = np.diff(np.sign(D[:, 1]))
iD_up = np.where(sign_change == 2)[0]   # up-crossing
iD_down = np.where(sign_change == -2)[0] # down-crossing

# Pilih salah satu sesuai jumlah titik yang lebih banyak
iD = iD_up if len(iD_up) >= len(iD_down) else iD_down

# ------------------------------------------
# 4. Hitung tinggi dan periode tiap gelombang
# ------------------------------------------
Heights = []
Periods = []

for k in range(len(iD) - 1):
    # Ambil segmen data antar dua zero-crossing
    segment = D[iD[k]:iD[k+1]+1, :]
    # Tinggi = selisih antara puncak dan lembah
    height = np.max(segment[:, 1]) - np.min(segment[:, 1])
    # Periode = selisih waktu antar crossing
    period = np.max(segment[:, 0]) - np.min(segment[:, 0])
    Heights.append(height)
    Periods.append(period)

# Konversi ke array numpy
Heights = np.array(Heights)
Periods = np.array(Periods)

# ------------------------------------------
# 5. Menampilkan hasil ringkas
# ------------------------------------------
print("Jumlah gelombang terdeteksi:", len(Heights))
print(f"Tinggi maksimum gelombang (Hmax): {np.max(Heights):.5f} m")
print(f"Tinggi signifikan (Hs, 1/3 tertinggi): {np.mean(np.sort(Heights)[-len(Heights)//3:]):.5f} m")
print(f"Periode rata-rata (Ts): {np.mean(Periods):.5f} s")
