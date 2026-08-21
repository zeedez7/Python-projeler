# coding=utf-8
from pathlib import Path

"""
    Dosya okuma ve yazma işlemleri
    Öğrenci notlarını tutan bir dosya olsun
"""

# Yazmak için dosya oluştur

dosya_yolu = Path(__file__).with_name('notlar.text')
dosya = dosya_yolu.open('w', encoding='utf-8')

notlar = {
    "ali": 45,
    "ahmet": 90,
    "veli": 75,
    "mehmet": 60,
    "serdar": 85,
    "ayse": 40
}

for item in notlar.items():
    dosya.write(str(item))
    dosya.write('\n')

dosya.close()

# Dosyayı okumak için tekrar açtık
dosya = dosya_yolu.open('r', encoding='utf-8')
for i in dosya.readlines():
    print(i)

dosya.close()
