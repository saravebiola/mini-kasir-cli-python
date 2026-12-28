# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 10:51:45 2026

@author: Sara Vee
"""

print("Percetakan 'Cepat Jaya'")
print("-----------------------")

nama = input("Nama Pelanggan : ")
kode = input("Kode Layanan [F/W/C] : ")
lembar = int(input("Jumlah Lembar : "))
jilid = input("Jilid [Y/T] : ")

def jenis_layanan(kode) :
    if kode == "F" :
        jenis_layanan = "Fotocopy Hitam Putih"
    elif kode == "W" :
        jenis_layanan = "Fotocopy Warna"
    else :
        jenis_layanan = "Cetak Dokumen"
    return jenis_layanan

def harga_layanan(kode, lembar) :
    if kode == "F" :
        if lembar <= 50 :
            harga = 300
        elif lembar <= 100 :
            harga = 250
        else : 
            harga = 200
    elif kode == "W" :
        harga = 1500
    else : 
        harga = 500
    return harga

def biaya_jilid(jilid) :
    if jilid == "Y" :
        tambah = 5000
    else :
        tambah = 0
    return tambah

def hitung_total(harga, tambah, lembar) :
    total_bayar = (harga * lembar) + tambah
    return total_bayar

jenis = jenis_layanan(kode)
harga = harga_layanan(kode, lembar)
tambah = biaya_jilid(jilid)
total = hitung_total(harga, tambah, lembar)

print("--------------------------------------")
print("Harga Per Lembar       : Rp", harga)
print("Jenis Layanan          :", jenis)
print("Biaya Jilid            : Rp", tambah)
print("Pelanggan Dengan Nama  :", nama)
print("Jumlah Bayar Sebesar   : Rp", int(total))