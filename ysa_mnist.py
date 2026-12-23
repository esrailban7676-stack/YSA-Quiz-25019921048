# YSA Quiz - MNIST El Yazısı Rakam Tanıma
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Windows terminalinde Türkçe karakter hatasını önler
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

tf.random.set_seed(42)
np.random.seed(42)
os.makedirs("sonuclar", exist_ok=True)

# ---------- Aşama 1: Veri setinin hazırlanması ----------
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

print("Eğitim verisi:", x_train.shape, "Etiketler:", y_train.shape)
print("Test verisi  :", x_test.shape, "Etiketler:", y_test.shape)

plt.figure(figsize=(12, 3))
for i in range(5):
    plt.subplot(1, 5, i + 1)
    plt.imshow(x_train[i], cmap="gray")
    plt.title(f"Etiket: {y_train[i]}")
    plt.axis("off")
plt.tight_layout()
plt.savefig("sonuclar/ornek_goruntuler.png")
plt.show()

# Piksel değerlerini 0-255 aralığından 0-1 aralığına getir
x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

# ---------- Aşama 2: Modelin oluşturulması ----------
model = keras.Sequential([
    keras.Input(shape=(28, 28)),             # Giriş katmanı
    layers.Flatten(),                        # 28x28 -> 784
    layers.Dense(128, activation="relu"),    # 1. gizli katman
    layers.Dense(64, activation="relu"),     # 2. gizli katman
    layers.Dense(10, activation="softmax"),  # Çıkış katmanı
])
model.summary()

# ---------- Aşama 3: Modelin eğitilmesi ----------
# Etiketler tam sayı (0-9) olduğu için sparse_categorical_crossentropy
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)
history = model.fit(x_train, y_train, epochs=5, batch_size=64)

# ---------- Aşama 4: Test ve görselleştirme ----------
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
print(f"Test doğruluğu: {test_acc:.4f} (%{test_acc * 100:.2f})")
print(f"Test kaybı    : {test_loss:.4f}")

epochs = range(1, 6)
plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
plt.plot(epochs, history.history["accuracy"], marker="o")
plt.title("Eğitim Doğruluğu")
plt.xlabel("Epoch")
plt.ylabel("Doğruluk")
plt.xticks(epochs)
plt.grid(True)
plt.subplot(1, 2, 2)
plt.plot(epochs, history.history["loss"], marker="o", color="red")
plt.title("Eğitim Kaybı")
plt.xlabel("Epoch")
plt.ylabel("Kayıp")
plt.xticks(epochs)
plt.grid(True)
plt.tight_layout()
plt.savefig("sonuclar/egitim_grafikleri.png")
plt.show()

# Test setinden rastgele 5 farklı görüntü
secilen = np.random.choice(len(x_test), 5, replace=False)
olasiliklar = model.predict(x_test[secilen], verbose=0)
tahminler = np.argmax(olasiliklar, axis=1)

plt.figure(figsize=(12, 3))
for i, idx in enumerate(secilen):
    renk = "green" if tahminler[i] == y_test[idx] else "red"
    plt.subplot(1, 5, i + 1)
    plt.imshow(x_test[idx], cmap="gray")
    plt.title(f"Tahmin: {tahminler[i]}\nGerçek: {y_test[idx]}", color=renk)
    plt.axis("off")
    print(f"Tahmin: {tahminler[i]} | Gerçek: {y_test[idx]}")
plt.tight_layout()
plt.savefig("sonuclar/tahminler.png")
plt.show()

# Sonuçları dosyaya yaz
with open("sonuclar/sonuclar.txt", "w", encoding="utf-8") as f:
    for e in range(5):
        f.write(f"Epoch {e + 1}: doğruluk={history.history['accuracy'][e]:.4f}, "
                f"kayıp={history.history['loss'][e]:.4f}\n")
    f.write(f"\nTest doğruluğu: {test_acc:.4f}\nTest kaybı: {test_loss:.4f}\n\n")
    for i, idx in enumerate(secilen):
        f.write(f"Tahmin: {tahminler[i]} | Gerçek: {y_test[idx]}\n")
