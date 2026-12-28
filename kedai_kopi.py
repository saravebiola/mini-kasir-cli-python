# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 10:16:50 2026

@author: Sara Vee
"""

print("Kedai Kopi 'Ngopi Yuk'")
print("----------------------")

nama=input("Nama Pembeli : ")
minum=input("Kode Minuman [K/T/M] : ")
topping=input("Kode Topping [1/2/3/4] : ")
jumlah=int(input("Jumlah Gelas : "))
takeaway=input("Takeaway [Y/T] : ")

def jenis_minuman(minum) :
    if minum == "K" :
        jenis = "Kopi Susu"
    elif minum == "T" :
        jenis = "Teh Tarik"
    else :
        jenis = "Matcha Latte"
    return jenis

def harga_minuman(minum) :
    if minum == "K" :
        harga = 18000
    elif minum == "T" :
        harga = 15000
    else :
        harga = 25000
    return harga

def harga_topping(topping) :
    if topping == "1" :
        print("Tanpa Topping")
        tambah = 0
    elif topping == "2" :
        print("Tambah Topping Boba")
        tambah = 3000
    elif topping == "3" :
        print("Tambah Topping Jelly")
        tambah = 4000
    else :
        print("Tambah Topping Keju")
        tambah = 5000
    return tambah

def hitung_total(harga, tambah, jumlah, takeaway) :
    if takeaway == "Y" :
        biaya_kemasan = 2000 * jumlah
    else :
        biaya_kemasan = 0
    total_bayar = (harga + tambah) * jumlah + biaya_kemasan
    return biaya_kemasan, total_bayar

jenis = jenis_minuman(minum)
harga = harga_minuman (minum)
tambah = harga_topping(topping)
kemasan, total = hitung_total(harga, tambah, jumlah, takeaway)

print("------------------------------------------")
print("Harga Minuman         : Rp", harga)
print("Jenis Minuman         :", jenis)
print("Harga Topping         : Rp", tambah)
print("Biaya Kemasan         : Rp", kemasan)
print("Pembeli Dengan Nama   :", nama)
print("Jumlah Bayar Sebesar  : Rp", int(total))