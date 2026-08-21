# coding=utf-8
from pathlib import Path

"""
    Girdiğimiz bir sayıya kadar ki asal olan bütün sayıları listeleme
"""

deger = int(input("Kaça kadar ki asal sayıları arıyorsunuz? : "))
asal = []

for i in range(2, deger):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        asal.append(i)
        
with Path(__file__).with_name('asalSayi.txt').open('w', encoding='utf-8') as dosya:
    dosya.write(f'0 - {deger} Arasinda Olan Asal Sayilar: ')
    dosya.write(str(asal))
#print("\n0 - {} arasında toplam {} tane asal sayı vardır.".format(deger, len(asal)))
