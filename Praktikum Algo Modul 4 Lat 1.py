# -*- coding: utf-8 -*-
"""
Created on Wed Oct  8 20:52:17 2025

@author: LENOVO
"""

# Program mencetak pola angka menurun berdasarkan input

n = int(input("Masukkan angka: "))

for i in range(n, 0, -1):
    print(str(i) * i)