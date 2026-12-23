# 🔢 MNIST ile El Yazısı Rakam Tanıma

![Python](https://img.shields.io/badge/Python-3-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-orange)
![Test doğruluğu](https://img.shields.io/badge/Test%20do%C4%9Frulu%C4%9Fu-%2597.44-brightgreen)

| | |
|---|---|
| **Ad Soyad** | Esra İlban |
| **Öğrenci No** | [ÖĞRENCİ NO] |

## 🎯 Projenin Amacı
El yazısıyla yazılmış bir rakam görüntüsünün 0-9 arasındaki hangi rakama ait olduğunu tahmin eden bir yapay sinir ağı geliştirmek.

## 📊 Veri Seti
**MNIST:** 28x28 piksel, gri tonlamalı el yazısı rakam görüntüleri.

| Bölüm | Örnek sayısı | Boyut |
|---|---|---|
| Eğitim | 60.000 | (60000, 28, 28) |
| Test | 10.000 | (10000, 28, 28) |

![Örnek görüntüler](sonuclar/ornek_goruntuler.png)

## 🛠️ Kullanılan Teknolojiler
- **Python**
- **TensorFlow / Keras:** modelin kurulması ve eğitilmesi
- **NumPy:** sayısal işlemler
- **Matplotlib:** grafikler ve görselleştirme

## 🧠 Model Mimarisi

| Katman | Nöron | Aktivasyon | Parametre |
|---|---|---|---|
| Giriş (Flatten) | 784 | - | 0 |
| Gizli katman 1 | 128 | ReLU | 100.480 |
| Gizli katman 2 | 64 | ReLU | 8.256 |
| Çıkış | 10 | Softmax | 650 |
| **Toplam** | | | **109.386** |

## ⚙️ Eğitim Parametreleri

| Parametre | Değer |
|---|---|
| Optimizer | Adam |
| Epoch | 5 |
| Batch size | 64 |
| Kayıp fonksiyonu | Sparse Categorical Crossentropy |
| Metrik | Accuracy |

## 📈 Sonuçlar

**Test doğruluğu: %97,44** | **Test kaybı: 0,0879**

| Epoch | Eğitim doğruluğu | Eğitim kaybı |
|---|---|---|
| 1 | 0,9211 | 0,2705 |
| 2 | 0,9661 | 0,1119 |
| 3 | 0,9765 | 0,0765 |
| 4 | 0,9829 | 0,0563 |
| 5 | 0,9876 | 0,0423 |

![Eğitim grafikleri](sonuclar/egitim_grafikleri.png)

### Örnek Tahminler
Test setinden rastgele seçilen 5 görüntünün tamamı doğru tahmin edildi.

![Tahminler](sonuclar/tahminler.png)

## 🚀 Çalıştırma

```bash
pip install -r requirements.txt
python ysa_mnist.py
```

Grafikler ve sonuçlar `sonuclar/` klasörüne kaydedilir.

## 📁 Proje Yapısı

```
├── ysa_mnist.py          # Python kaynak kodu
├── ysa_mnist.ipynb       # Aynı kodun not defteri hali
├── requirements.txt      # Gerekli kütüphaneler
├── README.md
└── sonuclar/
    ├── ornek_goruntuler.png
    ├── egitim_grafikleri.png
    ├── tahminler.png
    └── sonuclar.txt
```

## 💬 Soruların Cevapları

**1. Görüntüleri neden normalize ettiniz?**

[CEVAP]

**2. Çıkış katmanında neden 10 nöron kullandınız?**

[CEVAP]

**3. Softmax aktivasyon fonksiyonunun görevi nedir?**

[CEVAP]

**4. Bir epoch içerisindeki ve toplam iterasyon sayısı nedir?**

- Bir epoch: 60.000 / 64 = 937,5 → son eksik batch ile **938 iterasyon**
- Toplam: 938 × 5 = **4.690 iterasyon**

**5. Modelin başarı oranı nedir? Performansı artırmak için neler yapılabilir?**

Test doğruluğu **%97,44**.

[CEVAP: performansı artırmak için öneriler]
