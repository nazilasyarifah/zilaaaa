# list kosong
list_kosong = []

# list yang berisi kumpulan string
list_buah = ['Mangga', 'Apel', 'Melon', 'Alpukat']
print(list_buah)
# ubah data pertama
list_buah[0] = 'Jeruk'
print(list_buah)
# ubah data terakhir
list_buah[-1] = 'Srikaya'
print(list_buah)
# ubah data dalam range
list_buah[1:3] = ['Naga', 'Pepaya']
print(list_buah)
# tambah data di belakang list
list_buah.append('Semangka')
print(list_buah)
# tambah data di index mana pun dalam list
list_buah.insert(2, 'Manggis')
print(list_buah)
# list yang kumpulan integer

list_nilai = [80, 70, 90, 60]

# list campuran
list_jawaban = [120, 22, 43, 'Presiden Prabowo', False]
print('list_kosong:', list_kosong)
print('list_buah:', list_buah)
print('list_nilai:', list_nilai)
print('list_jawaban:', list_jawaban)
print(list_buah[0:1])
print(list_buah[0:2])
print(list_buah[1:3])
