# Python Mini Projeler

Bu depo, temel Python örneklerinden ağ, veritabanı ve masaüstü arayüzü
örneklerine uzanan **29 bağımsız eğitim projesi** içerir. Ana kaynaklar
`python_mini_projeler-master/` altındadır; her numaralı klasör ayrı çalışır.

## Proje grupları

- **00–10:** Python temelleri, matematik, dosya işlemleri ve terminal oyunları
- **11–19:** web verisi, sistem bilgisi, MongoDB ve SQLite örnekleri
- **20–24:** PyQt5 ile TV akışı, liste ve finans arayüzleri
- **25–28:** sınıflar, todo modeli, Tk hesap makinesi ve aranabilir PyQt5 liste

Webden veri alan eski örnekler üçüncü taraf sitelerin HTML/RSS yapısına bağlıdır;
site kapanmış veya yapısı değişmişse boş sonuç ya da HTTP hatası verebilir.
MongoDB örneği ayrıca yerelde çalışan bir MongoDB sunucusu bekler. GUI örnekleri
grafik oturumu gerektirir.

## Kurulum

Python 3.10 veya daha yeni bir sürüm ve sanal ortam önerilir:

```bash
git clone <depo-adresi>
cd Python-projeler
python3 -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Yalnızca standart kütüphane kullanan terminal projeleri için bağımlılık kurmak
gerekmez. Örneğin:

```bash
python "python_mini_projeler-master/06 - Faktoriyel Alma/main.py"
```

Bir GUI örneği çalıştırmak için:

```bash
python "python_mini_projeler-master/21 - Çarpım Tablosu GUI/main.py"
```

## Test

Geliştirme testleri için `pytest` kurup depo kökünde çalıştırın:

```bash
python -m pip install pytest
python -m pytest -q
python -m compileall -q python_mini_projeler-master
```

Her proje bağımsız bir eğitim örneğidir; tek bir ortak uygulama giriş noktası
yoktur. Çalıştırmak istediğiniz klasördeki `main.py` dosyasını kullanın.
