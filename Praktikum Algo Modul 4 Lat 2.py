# -*- coding: utf-8 -*-
"""
Created on Wed Oct  8 20:53:27 2025

@author: LENOVO
"""

while True:
    bulan = int(input("Masukkan bulan (1-12): "))
    tahun = int(input("Masukkan tahun: "))

    if bulan < 1 or bulan > 12:
        print("Bulan tidak valid, silakan coba lagi.")
        continue  # kembali ke awal loop

    if bulan == 2:
        # cek tahun kabisat
        if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
            hari = 29
        else:
            hari = 28
    elif bulan in [1, 3, 5, 7, 8, 10, 12]:
        hari = 31
    else:
        hari = 30

    print(f"Jumlah hari pada bulan {bulan} tahun {tahun} adalah {hari} hari.")

    # tanya apakah ingin ulang
    ulang = input("Ingin cek lagi? (y/n): ")
    if ulang.lower() != 'y':
        break