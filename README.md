# MNIST ile El Yazısı Rakam Tanıma

**Ad Soyad:** [AD SOYAD]
**Öğrenci No:** [ÖĞRENCİ NO]

## Projenin Amacı
MNIST veri setini kullanarak, el yazısı rakam görüntüsünün 0-9 arasındaki hangi rakama ait olduğunu tahmin eden bir yapay sinir ağı geliştirmek.

## Veri Seti
MNIST: 28x28 piksel gri tonlamalı görüntüler, 60.000 eğitim ve 10.000 test örneği.

## Kullanılan Teknolojiler
Python, TensorFlow / Keras, NumPy, Matplotlib

## Model Mimarisi

| Katman | Nöron | Aktivasyon | Parametre |
|---|---|---|---|
| Giriş (Flatten) | 784 | - | 0 |
| Gizli katman 1 | 128 | ReLU | 100.480 |
| Gizli katman 2 | 64 | ReLU | 8.256 |
| Çıkış | 10 | Softmax | 650 |
| **Toplam** | | | **109.386** |

## Eğitim Parametreleri
- Optimizer: Adam
- Epoch: 5
- Batch size: 64
- Kayıp fonksiyonu: Sparse Categorical Crossentropy
- Metrik: Accuracy

## Sonuçlar
- Test doğruluğu: [TEST DOĞRULUĞU]
- Test kaybı: [TEST KAYBI]

![Örnek görüntüler](sonuclar/ornek_goruntuler.png)
![Eğitim grafikleri](sonuclar/egitim_grafikleri.png)
![Tahminler](sonuclar/tahminler.png)

## Soruların Cevapları

**1. Görüntüleri neden normalize ettiniz?**
[CEVAP]

**2. Çıkış katmanında neden 10 nöron kullandınız?**
[CEVAP]

**3. Softmax aktivasyon fonksiyonunun görevi nedir?**
[CEVAP]

**4. Bir epoch içerisindeki ve toplam iterasyon sayısı nedir?**
[CEVAP]

**5. Modelin başarı oranı nedir? Performansı artırmak için neler yapılabilir?**
[CEVAP]
