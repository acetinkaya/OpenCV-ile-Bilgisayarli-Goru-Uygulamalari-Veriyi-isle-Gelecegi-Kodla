import cv2  # Görüntü işleme işlemleri için OpenCV kütüphanesi
import numpy as np # Diziler oluşturmak ve sayısal işlemler yapmak için kullanılır.


# Örnek resim bulunamadığında kullanabileceğimiz bir test görseli oluşturuyoruz.
def test_gorseli():
    # 360x480 boyutlarında, koyu renkli bir arka plan oluşturuyoruz.
    g = np.full((360, 480, 3), 25, dtype=np.uint8)

    # Görselin üzerine 40 piksel aralıklarla dikey çizgiler çiziyoruz.
    for i in range(0, 480, 40):
        cv2.line(g, (i, 0), (i, 360), (60, 60, 60), 1)

    # Aynı şekilde yatay çizgiler çizerek kareli bir görünüm elde ediyoruz.
    for i in range(0, 360, 40):
        cv2.line(g, (0, i), (480, i), (60, 60, 60), 1)

    # Görselin ortasına turuncu renkte dolu bir dikdörtgen ekliyoruz.
    cv2.rectangle(g, (140, 100), (340, 260), (0, 140, 255), -1)

    # Dikdörtgenin içine mavi renkte dolu bir daire çiziyoruz.
    cv2.circle(g, (240, 180), 55, (230, 60, 60), -1)

    # Dairenin üzerine beyaz renkte ROI yazısını ekliyoruz.
    cv2.putText(g, "ROI", (196, 192), cv2.FONT_HERSHEY_SIMPLEX,
                1.1, (255, 255, 255), 3)

    # Oluşturduğumuz görseli ana programa geri gönderiyoruz.
    return g


# Dosya yolunu kullanarak resmi okumaya çalışıyoruz.
gorsel = cv2.imread("veri/resim/ornek.jpg")

# Resim okunamazsa yukarıda hazırladığımız test görselini kullanıyoruz.
if gorsel is None:
    gorsel = test_gorseli()

# İşlemler sırasında boyutların aynı kalması için resmi 480x360 boyutuna getiriyoruz.
gorsel = cv2.resize(gorsel, (480, 360))

# Görselin yüksekliğini ve genişliğini alıyoruz.
# shape[:2] kullanarak kanal sayısını almadan sadece ilk iki bilgiyi seçiyoruz.
h, w = gorsel.shape[:2]


# ROI (Region of Interest) yani ilgilenilen bölgenin koordinatlarını belirliyoruz.
# x1 ve y1 başlangıç, x2 ve y2 ise bitiş koordinatlarını gösteriyor.
x1, y1, x2, y2 = 120, 80, 360, 280

# Belirlediğimiz koordinatlar arasındaki bölümü ana görselden kesiyoruz.
roi = gorsel[y1:y2, x1:x2]

# Orijinal görseli bozmamak için onun bir kopyasını oluşturuyoruz.
roi_gosterim = gorsel.copy()

# Seçtiğimiz ROI bölgesinin etrafına yeşil bir dikdörtgen çiziyoruz.
cv2.rectangle(roi_gosterim, (x1, y1), (x2, y2), (0, 255, 0), 2)

# Dikdörtgenin üst tarafına ROI yazısını ekliyoruz.
cv2.putText(roi_gosterim, "ROI", (x1, y1 - 8),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

# Orijinal görselin ve seçilen bölgenin boyutlarını ekrana yazdırıyoruz.
print("Orijinal boyut :", gorsel.shape)
print("ROI boyutu     :", roi.shape)


# Bulanıklaştırma işlemini göstermek için görselin bir kopyasını alıyoruz.
roi_islenmis = gorsel.copy()

# Sadece seçtiğimiz ROI bölgesine Gaussian Blur uyguluyoruz.
# (51, 51) bulanıklaştırma filtresinin boyutunu belirtir.
# 0 değeri sigma değerinin otomatik hesaplanmasını sağlar.
roi_islenmis[y1:y2, x1:x2] = cv2.GaussianBlur(
    roi_islenmis[y1:y2, x1:x2], (51, 51), 0)


# Görselin merkez noktasını buluyoruz.
# // operatörü sonucu tam sayı olarak elde etmemizi sağlar.
merkez = (w // 2, h // 2)

# Görseli kaç derece döndüreceğimizi belirliyoruz.
ACI = 30

# Görselin boyutunu değiştirmeden döndürmek için ölçeği 1 olarak ayarlıyoruz.
OLCEK = 1.0

# Döndürme işlemi için gerekli dönüşüm matrisini oluşturuyoruz.
M = cv2.getRotationMatrix2D(merkez, ACI, OLCEK)

# Oluşturduğumuz matrisi kullanarak görseli 30 derece döndürüyoruz.
# Son parametre, görüntünün dışında kalan alanların rengini belirliyor.
dondurulmus = cv2.warpAffine(gorsel, M, (w, h),
                             borderValue=(20, 20, 20))

# Döndürülmüş görselin üzerine kaç derece döndürüldüğünü yazıyoruz.
cv2.putText(dondurulmus, str(ACI) + " derece", (10, 28),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)


# Görselin merkezinden yakınlaştırma yapmak için bir fonksiyon oluşturuyoruz.
def dijital_zoom(kare, kat=2.0):

    # Gelen görselin yüksekliğini ve genişliğini alıyoruz.
    yuk, gen = kare.shape[:2]

    # Yakınlaştırma oranına göre kesilecek yeni bölgenin boyutlarını hesaplıyoruz.
    yeni_g, yeni_y = int(gen / kat), int(yuk / kat)

    # Kesilecek bölgenin başlangıç koordinatlarını buluyoruz.
    # Böylece görselin tam ortasındaki alanı seçmiş oluyoruz.
    x0 = (gen - yeni_g) // 2
    y0 = (yuk - yeni_y) // 2

    # Hesapladığımız koordinatlara göre görselin ortasındaki bölümü kesiyoruz.
    kirpik = kare[y0:y0 + yeni_y, x0:x0 + yeni_g]

    # Kestiğimiz küçük bölümü tekrar ilk görselin boyutlarına getiriyoruz.
    # Bu işlem sayesinde görüntü yakınlaştırılmış gibi görünür.
    return cv2.resize(kirpik, (gen, yuk), interpolation=cv2.INTER_LINEAR)


# Fonksiyonu 2 kat yakınlaştırma yapacak şekilde çağırıyoruz.
zoomlu = dijital_zoom(gorsel, 2.0)

# Yakınlaştırılmış görselin üzerine zoom oranını yazıyoruz.
cv2.putText(zoomlu, "2x dijital zoom", (10, 28),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)


# İlk satırda ROI seçimi ve bulanıklaştırılmış görselleri yan yana birleştiriyoruz.
ust = np.hstack([roi_gosterim, roi_islenmis])

# İkinci satırda döndürülmüş ve yakınlaştırılmış görselleri yan yana birleştiriyoruz.
alt = np.hstack([dondurulmus, zoomlu])

# Oluşturduğumuz iki satırı dikey olarak birleştirerek tek bir panel elde ediyoruz.
panel = np.vstack([ust, alt])


# Her görselin üzerine hangi işlemi gösterdiğini açıklayan başlıklar ekliyoruz.
# Konumlar, her başlığın ilgili görselin sol alt tarafında görünmesini sağlar.
for metin, konum in [("1. ROI secimi", (10, h - 12)),
                     ("2. Sadece ROI bulanik", (w + 10, h - 12)),
                     ("3. Dondurme", (10, 2 * h - 12)),
                     ("4. Dijital zoom", (w + 10, 2 * h - 12))]:

    # Başlıkları beyaz renkte panelin üzerine yazdırıyoruz.
    cv2.putText(panel, metin, konum, cv2.FONT_HERSHEY_SIMPLEX,
                0.55, (255, 255, 255), 2)


# Dört farklı işlemin sonucunu tek pencerede gösteriyoruz.
cv2.imshow("2. Ders - ROI, Dondurme, Zoom", panel)

# Kullanıcıya pencereyi kapatmak için herhangi bir tuşa basabileceğini söylüyoruz.
print("\n[i] Kapatmak için herhangi bir tuşa basın.")

# Bir tuşa basılana kadar pencerenin açık kalmasını sağlıyoruz.
cv2.waitKey(0)

# İşlem tamamlandığında açık olan tüm OpenCV pencerelerini kapatıyoruz.
cv2.destroyAllWindows()
