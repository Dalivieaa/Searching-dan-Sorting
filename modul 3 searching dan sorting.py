MODUL 3 SEARCHING DAN SORTING #

# linear search mencari data satu satu
def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
        return -1

def linear_search(arr,target):
    for i in range(len(arr)):
         if arr[i] == target:
            return i
    return -1

data = [12,7,25,9,15]
angka_dicari = 9

hasil = linear_search(data, angka_dicari)
if hasil != -1:
    print("angka", angka_dicari, "ada di indeks ke:", hasil)
else:
    print("angka tidak ditemukan")

#2. binary search membagi data menjadi dua belahh tengah
def binary_search(arr, target):
    left = 0
    right = len(arr) -1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif target < arr[mid]:
            right = mid -1
        else:
            left = mid + 1
    return -1

data = [10,20,30,40,50]
angka_dicari = 40

hasil = binary_search(data, angka_dicari)
if hasil != -1:
    print("angka", angka_dicari, "ada di indeks ke:", hasil)
else:
    print("angka tidak ditemukan")

#3. naive string machine
text = "DATA STRUKTUR DATA"
pattern = "DATA"

for i in range(len(text) - len(pattern) + 1):
    if text[i : i + len(pattern)] == pattern:
        print("Ketemu di index", i)

# 4. KMP
def hitung_lps(p):
    m = len(p)
    lps = [0] * m
    j, i = 0, 1
    
    while i < m:
        if p[i] == p[j]:
            j += 1
            lps[i] = j
            i += 1
        elif j > 0:
            j = lps[j-1]
        else:
            lps[i] = 0
            i += 1
    return lps

pattern = "ABABAC"
hasil_lps = hitung_lps(pattern)

print("Pattern:", pattern)
print("LPS Table:", hasil_lps) 
