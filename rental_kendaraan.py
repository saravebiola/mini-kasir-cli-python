# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 09:41:32 2026

@author: Sara Vee
"""

print("Rental 'Jaya Motor'")
print("-------------------")

nama=input("Masukkan Nama Penyewa : ")
kode=input("Kode Kendaraan [M/A/X] : ")
lama=int(input("Lama Sewa (hari) : "))

def tarif_sewa(kode) :
    if kode == "M" :
        tarif = 50000
    elif kode == "A" :
        tarif = 250000
    else :
        tarif = 275000
    return tarif

def jenis_kendaraan(kode) :
    if kode == "M" :
        jenis_kendaraan = "Motor"
    elif kode == "A" :
        jenis_kendaraan = "Mobil Avanza"
    else :
        jenis_kendaraan = "Mobil Xenia"
    return jenis_kendaraan

def hitung_total(tarif, lama):
    total = tarif * lama
    if lama > 7 :
        diskon = 0.2 * total
    elif lama >= 3 and lama <= 7 :
        diskon = 0.1 * total
    else :
        diskon = 0
    total_bayar = total - diskon
    return diskon, total_bayar

tarif = tarif_sewa(kode)
kendaraan = jenis_kendaraan(kode)
diskon, total = hitung_total(tarif, lama)

print("---------------------------------")
print("Tarif Sewa               : Rp", tarif)
print("Jenis Kendaraan          :", kendaraan)
print("Diskon                   : Rp", int(diskon))
print("Penyewa Dengan Nama      :", nama)
print("Jumlah Bayar Sebesar     : Rp", int(total))