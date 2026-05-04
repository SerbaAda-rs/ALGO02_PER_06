print(" ===== 10 DATA INSERTION ======= ")


def insertion_sort(data):
    count = 0
  

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            count += 1       # Hanya bertambah JIKA data di kiri LEBIH BESAR
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    return data, count

data = [17, 23, 2, 7, 4, 9, 11, 6, 28, 42]
hasil, langkah = insertion_sort(data.copy())


print("Data Awal:", data)
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)

#jumlah perbandingan 16