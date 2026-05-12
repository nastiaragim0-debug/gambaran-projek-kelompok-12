import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.figure(figsize=(8, 5)) # Mengatur ukuran gambar (lebar, tinggi)
plt.plot(x, y, marker='o', color='b', linestyle='-', linewidth=2) # Membuat garis
plt.title('Contoh Grafik Garis') # Judul Grafik
plt.xlabel('Nilai X') # Label Sumbu X
plt.ylabel('Nilai Y') # Label Sumbu Y
plt.grid(True) # Menampilkan grid (kotak-kotak latar)
plt.show() # Menampilkan grafik

kategori = ['', 'jerapeluk', 'mangga', 'anggur']
jumlah = [10, 15, 7, 12]

plt.figure(figsize=(8, 5))
plt.bar(kategori, jumlah, color=['red', 'orange', 'green', 'purple'])
plt.title('Jumlah Buah di Toko')
plt.xlabel('Jenis Buah')
plt.ylabel('Jumlah')
plt.show()

# --- C. Grafik Scatter (Titik Sebaran) ---
# Data Acak
x_scatter = np.random.rand(50) * 100
y_scatter = np.random.rand(50) * 100

plt.figure(figsize=(8, 5))
plt.scatter(x_scatter, y_scatter, color='teal', alpha=0.6) # alpha mengatur ketejaman titik
plt.title('Hubungan Variabel X dan Y')
plt.xlabel('Sumbu X')
plt.ylabel('Sumbu Y')
plt.show()
