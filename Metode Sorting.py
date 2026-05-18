# 1.BUBBLE SORT 

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# data yg mau diurutkan
data = [5,3,8,1,2]

#pangil fungsi
hasil = bubble_sort(data)

#tampilkan hasil
print("data sebelum sorting", [5,3,8,1,2])
print("data setelah sorting:", hasil)


# 2.SELECTION SORT
def selection_sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr [min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

data = [5,3,2,4]
hasil = selection_sort(data)
print("hasil sorting:", hasil)


#3. QUICK SORT
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr

data = [5,3,4]
hasil = insertion_sort(data)
print("hasil sorting:", hasil)


#4.MERGE SORT
def merge_sort(arr):

    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
        
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    return arr

data = [8,4,2,6]
hasil = merge_sort(data)
print("hasil sorting:", hasil)


#5. Quick Sort
def quick_sort(arr):
    if len(arr) <+ 1:
        return arr
    pivot = arr[len(arr)//2]
    left = []
    middle = []
    right = []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)
        else:
            middle.append(x)
    return quick_sort(left) + middle + quick_sort(right)

data = [10,7,8,9]
hasil = quick_sort(data)
print("hasil sorting:", hasil)