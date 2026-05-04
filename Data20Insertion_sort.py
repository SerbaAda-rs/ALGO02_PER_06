print("==== Data 20 Insertion =====")

def insertion_sort(data):
    count = 0

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            count += 1
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    return data, count

data = [5, 2, 9, 1, 5, 6, 8, 10, 3, 7, 23, 93, 43, 58, 32, 11, 21, 44, 54, 23]
hasil, langkah = insertion_sort(data.copy())


print("Data Awal:", data)
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)

#jumlah perbandingan 41