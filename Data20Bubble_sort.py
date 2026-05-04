print("===== Bubble Sort ====")
print("===== Rahmadi_552010125009 =====")

def bubble_sort(data):
    n = len(data)
    count = 0  # Variabel untuk menghitung jumlah perbandingan

    for i in range(n):
        # n - i - 1 karena elemen terakhir sudah pasti di posisi yang benar setelah satu putaran
        for j in range(0, n - i - 1):
            count += 1  # Perbandingan terjadi di sini
            if data[j] > data[j + 1]:
                # Tukar posisi jika elemen kiri lebih besar dari kanan
                data[j], data[j + 1] = data[j + 1], data[j]

    return data, count

data = [5, 2, 9, 1,  6, 12, 19, 24, 45, 15, 32, 16, 52, 77, 63, 66, 43, 11, 59, 93]
hasil, langkah = bubble_sort(data.copy())

print("Data Awal: [5, 2, 9, 1,  6, 12, 19, 24, 45, 15, 32, 16, 52, 77, 63, 66, 43, 11, 59, 93]")
print("Hasil Urut:", hasil)
print("Jumlah Perbandingan:", langkah)

#Jumlah perbandingan 190