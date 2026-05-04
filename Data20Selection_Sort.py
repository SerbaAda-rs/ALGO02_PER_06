print("======= Data 20 Selection ======")


def selection_sort(data):
    n = len(data)
    count = 0

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            count += 1
            if data[j] < data[min_index]:
                min_index = j

        data[i], data[min_index] = data[min_index], data[i]
    return data, count

data = [5, 2, 9, 1, 5, 6, 12, 38, 21, 30, 39, 41, 33, 48, 10, 36, 45, 55, 65, 59]
hasil, langkah = selection_sort(data.copy())


print("Data Awal:", data)
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)


#jumlah perbandingan 190
