import cv2 # Görüntü işleme işlemleri için OpenCV kütüphanesi
import numpy as np # Diziler oluşturmak ve sayısal işlemler yapmak için kullanılır.

# Görselin bilgisayardaki konumunu belirtiyoruz.
YOL = "resim/resim.jpg"

# Belirtilen konumdaki resmi okumaya çalışıyoruz.
gorsel = cv2.imread(YOL)

# Resim okunamadıysa boş bir görsel oluşturuyoruz.
if gorsel is None:
    print("Gorsel dosyasi bos geldi,lutfen ayarlamayi yapin")

    # 300 piksel yüksekliğinde, 400 piksel genişliğinde siyah bir görsel oluşturuyoruz.
    # 3 kanal kullanıldığı için görsel renkli (BGR) olacaktır.
    gorsel = np.zeros((300, 400, 3), dtype=np.uint8)

    # Görselin üzerine turuncu renkte dolu bir dikdörtgen çiziyoruz.
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)

    # Dikdörtgenin ortasına mavi renkte bir daire çiziyoruz.
    cv2.circle(gorsel, (200, 150), 60, (255, 0, 0))


# Görselin boyut bilgilerini alıyoruz.
# shape sırasıyla yükseklik, genişlik ve kanal sayısını verir.
yukseklik, genislik, kanal = gorsel.shape

# Görselin genel boyutunu ve ayrı ayrı özelliklerini ekrana yazdırıyoruz.
print("Gorselin boyutlari", gorsel.shape)
print("Gorselin yuksekligi", yukseklik)
print("Gorselin genisligi", genislik)
print("Gorselin kanali", kanal)

# Görseli yeni bir pencerede gösteriyoruz.
cv2.imshow("1.Gorsel", gorsel)

# Bir tuşa basılana kadar görsel penceresinin açık kalmasını sağlıyoruz.
cv2.waitKey(0)

# İşimiz bittiğinde açık olan OpenCV pencerelerini kapatıyoruz.
cv2.destroyAllWindows()
