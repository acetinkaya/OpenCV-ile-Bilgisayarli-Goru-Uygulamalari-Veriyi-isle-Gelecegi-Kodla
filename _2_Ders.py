import cv2 # Görüntü işleme işlemleri için OpenCV kütüphanesi
import numpy as np # Diziler oluşturmak ve sayısal işlemler yapmak için kullanılır.


# Bilgisayardaki bir resmi açmak ve özelliklerini incelemek için kullandığımız fonksiyon.
def resim_alma():
    # Resmin bulunduğu dosya yolunu belirtiyoruz.
    YOL = "resim/resim.jpg"

    # Belirtilen konumdaki resmi okumaya çalışıyoruz.
    gorsel = cv2.imread(YOL)

    # Resim okunamazsa kendimiz örnek bir görsel oluşturuyoruz.
    if gorsel is None:
        print("Gorsel dosyasi bos geldi,lutfen ayarlamayi yapin")

        # 300x400 boyutlarında siyah bir görsel oluşturuyoruz.
        gorsel = np.zeros((300, 400, 3), dtype=np.uint8)

        # Görselin üzerine turuncu renkte bir dikdörtgen çiziyoruz.
        cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)

        # Dikdörtgenin ortasına mavi renkte bir daire ekliyoruz.
        cv2.circle(gorsel, (200, 150), 60, (255, 0, 0))

    # Görselin yükseklik, genişlik ve kanal sayılarını alıyoruz.
    yukseklik, genislik, kanal = gorsel.shape

    # Görselin boyut bilgilerini ekrana yazdırıyoruz.
    print("Gorselin boyutlari", gorsel.shape)
    print("Gorselin yuksekligi", yukseklik)
    print("Gorselin genisligi", genislik)
    print("Gorselin kanali", kanal)

    # Okunan veya oluşturulan görseli ekranda gösteriyoruz.
    cv2.imshow("1.Gorsel", gorsel)

    # Bir tuşa basılana kadar görsel penceresinin açık kalmasını sağlıyoruz.
    cv2.waitKey(0)

    # İşimiz bittiğinde açık olan pencereleri kapatıyoruz.
    cv2.destroyAllWindows()


# Bilgisayarın kamerasından görüntü almak için kullandığımız fonksiyon.
def kamera_alma():
    print("Kamera fonksiyonu calismaya basladi...")

    # 0 numaralı kamerayı açıyoruz. Genellikle bilgisayarın kendi kamerası bu numarayla bulunur.
    kamera = cv2.VideoCapture(0)

    # Kamera açılıp kullanıma hazır hale gelmiş mi diye kontrol ediyoruz.
    if not kamera.isOpened():
        print("Kamera calismadi")
        return

    # Kameradan sürekli görüntü almak için döngü başlatıyoruz.
    while True:
        # Kameradan bir kare alıyoruz. ok değişkeni görüntünün başarılı alınıp alınmadığını belirtir.
        ok, kare = kamera.read()

        # Görüntü alınamadığında döngüden çıkıyoruz.
        if not ok:
            break

        # Kameradan gelen görüntüyü 400x300 boyutlarına getiriyoruz.
        kare = cv2.resize(kare, (400, 300))

        # Görüntüyü yatay olarak çeviriyoruz. Böylece ayna görüntüsü elde ediyoruz.
        kare = cv2.flip(kare, 1)

        # Kameradan gelen anlık görüntüyü ekranda gösteriyoruz.
        cv2.imshow("Kamera calisiyor", kare)

        # Klavyeden q tuşuna basıldığında döngüden çıkıyoruz.
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

       
    # Kamera bağlantısını serbest bırakıp açık pencereleri kapatıyoruz.
    kamera.release()
    cv2.destroyAllWindows()   


# Bu kontrol sayesinde dosya doğrudan çalıştırıldığında aşağıdaki kodlar devreye girer.
if __name__ == "__main__":
    print("Goruntu isleme workshop--> Resim Video Kamera Uygulamasi")

    # Önce bilgisayardaki resmi açıp inceliyoruz.
    resim_alma()

    # Daha sonra kamerayı çalıştırıyoruz.
    kamera_alma()
