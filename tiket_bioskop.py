# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 08:54:20 2026

@author: Sara Vee
"""

print("Tiket Bioskop Layar Lebar")
print("-------------------------")

nama=input("Masukkan Nama Pembeli : ")
kode=input("Masukkan Kode Studio [R/I/V] : ")
jumlah_tiket=int(input("Jumlah Tiket : "))

def harga_tiket(kode) :
    if kode == "R" :
        harga=35000
    elif kode == "I" :
        harga=75000
    else :
        harga=100000
    return harga

def jenis_studio(kode) :
    if kode == "R" :
        studio = "Regular"
    elif kode == "I" :
        studio = "IMAX"
    else :
        studio = "VIP"
    return studio

def hitung_total(harga, jumlah_tiket) :
    total = harga * jumlah_tiket
    if jumlah_tiket > 5 :
        diskon = 0.15 * total
    elif jumlah_tiket >= 3 and jumlah_tiket <= 5 :
        diskon = 0.1 * total
    else : 
        diskon = 0
    total_bayar = total-diskon
    return diskon, total_bayar

harga = harga_tiket(kode)
studio = jenis_studio(kode)
diskon, total = hitung_total(harga, jumlah_tiket)


print("-----------------------------------")
print("Harga Tiket            : Rp" , harga)
print("Jenis Studio           :", studio)
print("Diskon                 : Rp", int(diskon))
print("Pembeli Dengan Nama    :", nama)
print("Jumlah Bayar Sebesar   : Rp", int(total))