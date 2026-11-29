import os # Dosya ve klasör işlemlerini gerçekleştirmek için kullanılır.

import cv2  # Görüntü işleme işlemleri için OpenCV kütüphanesi
import numpy as np # Diziler oluşturmak ve sayısal işlemler yapmak için kullanılır.


# Burada NumPy ve OpenCV'nin toplama işlemini nasıl yaptığını karşılaştırıyoruz.
# uint8 veri tipi 0 ile 255 arasındaki değerleri tutabildiği için taşma meydana gelebilir.
a = np.uint8([[250]])
b = np.uint8([[20]])

print("=" * 55)
print(" ARİTMETİK TUZAĞI")
print("=" * 55)

# NumPy ile toplama yapıldığında sonuç 255'i geçtiği için başa döner ve 14 olur.
print("  NumPy   : 250 + 20 = " + str(int((a + b)[0][0])).rjust(3)
      + "   <- TAŞTI, başa döndü!")

# cv2.add kullanıldığında sonuç 255'i geçmez, en fazla 255 olarak kalır.
print("  cv2.add : 250 + 20 = " + str(int(cv2.add(a, b)[0][0])).rjust(3)
      + "   <- DOYDU, 255'te kaldı")

print("\n  Kural: Görüntü aritmetiğinde cv2.add / cv2.subtract kullanın.\n")


# Görüntünün üzerine ekleyeceğimiz filigranı hazırlayan fonksiyon.
def filigran_uret(genislik, yukseklik):

    # Görsel ile aynı boyutlarda, başlangıçta tamamen siyah bir katman oluşturuyoruz.
    kat = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)

    # Alt kısma filigranın yazılarının bulunacağı koyu renkli bir dikdörtgen çiziyoruz.
    cv2.rectangle(kat, (0, yukseklik - 46), (genislik, yukseklik),
                  (40, 20, 10), -1)

    # Alt kısma workshop adını yazıyoruz.
    cv2.putText(kat, "IYC Tech Workshop  |  Bilgisayarli Goru",
                (12, yukseklik - 16), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 220, 120), 2)

    # Görselin sağ üst tarafına isim ekliyoruz.
    cv2.putText(kat, "Ali Cetinkaya", (genislik - 230, 34),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (120, 220, 255), 2)

    # İsmin hemen altına bir çizgi çizerek filigranı tamamlıyoruz.
    cv2.line(kat, (genislik - 232, 44), (genislik - 40, 44),
             (120, 220, 255), 2)

    # Hazırladığımız filigran katmanını ana programa gönderiyoruz.
    return kat


# Kamera veya video üzerinden gelen görüntüye anlık olarak filigran ekleyen fonksiyon.
def canli_filigran(kaynak=0):

    # VideoCapture ile görüntü kaynağını açıyoruz.
    # 0 verilirse bilgisayarın varsayılan kamerası kullanılır.
    kap = cv2.VideoCapture(kaynak)

    # Kamera açılamazsa belirtilen video dosyasını açmayı deniyoruz.
    if not kap.isOpened():
        print("[!] Kamera açılamadı. Video dosyası deneniyor...")
        kap = cv2.VideoCapture("veri/video/ornek.mp4")

        # Video dosyası da açılamazsa fonksiyondan çıkıyoruz.
        if not kap.isOpened():
            print("[!] Görüntü kaynağı bulunamadı.")
            return

    # Görüntü kaynağından ilk kareyi almaya çalışıyoruz.
    ok, kare = kap.read()

    # İlk kare okunamazsa hata mesajı verip fonksiyondan çıkıyoruz.
    if not ok:
        print("[!] Kare okunamadı.")
        return

    # İlk kareyi 640x480 boyutlarına getiriyoruz.
    kare = cv2.resize(kare, (640, 480))

    # Görüntünün yükseklik ve genişlik bilgilerini alıyoruz.
    h, w = kare.shape[:2]

    # Görüntünün boyutlarına uygun filigranı oluşturuyoruz.
    filigran = filigran_uret(w, h)

    # Filigranın başlangıç saydamlık değerini belirliyoruz.
    # Değer arttıkça filigran daha belirgin hale gelir.
    saydamlik = 0.65

    # Görüntünün başlangıç parlaklık değerini sıfır yapıyoruz.
    parlaklik = 0

    # Kullanıcının programı çalıştırırken kullanabileceği tuşları gösteriyoruz.
    print("""
    ------------------------------------------------------
     KONTROLLER
       + / -   : filigran saydamlığı
       w / s   : parlaklık artır / azalt  (cv2.add)
       k       : kareyi 'ciktilar/' klasörüne kaydet
       q       : çık
    ------------------------------------------------------
    """)

    # Kaydedilen görüntülerin dosya isimlerini numaralandırmak için sayaç oluşturuyoruz.
    sayac = 0

    # Kamera veya video çalıştığı sürece görüntü almaya devam ediyoruz.
    while True:

        # Kaynaktan yeni bir görüntü karesi alıyoruz.
        ok, kare = kap.read()

        # Kare alınamadığında video dosyasının başına dönüyoruz.
        # Böylece video bittiğinde tekrar baştan oynatılabiliyor.
        if not ok:
            kap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        # Gelen görüntüyü ilk kareyle aynı boyutlara getiriyoruz.
        kare = cv2.resize(kare, (w, h))

        # Eğer görüntü bilgisayar kamerasından geliyorsa ayna görüntüsü oluşturuyoruz.
        if kaynak == 0:
            kare = cv2.flip(kare, 1)

        # Parlaklık değeri sıfırdan farklıysa görüntünün parlaklığını değiştiriyoruz.
        if parlaklik != 0:

            # Görüntüyle aynı boyutlarda, parlaklık değerinden oluşan bir matris hazırlıyoruz.
            sabit = np.full(kare.shape, abs(parlaklik), dtype=np.uint8)

            # Parlaklık pozitifse görüntüye ekleme, negatifse çıkarma işlemi yapıyoruz.
            # cv2.add ve cv2.subtract kullanarak değerlerin 0-255 aralığında kalmasını sağlıyoruz.
            kare = cv2.add(kare, sabit) if parlaklik > 0 \
                else cv2.subtract(kare, sabit)

        # Ana görüntü ile filigranı belirtilen saydamlık oranında birleştiriyoruz.
        # İlk görüntünün ağırlığı 1.0, filigranın ağırlığı ise saydamlik değeridir.
        sonuc = cv2.addWeighted(kare, 1.0, filigran, saydamlik, 0)

        # Ekranın üst kısmında mevcut saydamlık ve parlaklık değerlerini gösteriyoruz.
        cv2.putText(sonuc, "saydamlik=" + format(saydamlik, ".2f")
                    + "  parlaklik=" + format(parlaklik, "+d"),
                    (12, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)

        # Filigran eklenmiş görüntüyü ekranda gösteriyoruz.
        cv2.imshow("2. Ders - Canli Filigran", sonuc)

        # Kullanıcının bastığı tuşu kontrol ediyoruz.
        # waitKey(1) görüntünün kısa süre gösterilmesini ve klavyenin kontrol edilmesini sağlar.
        tus = cv2.waitKey(1) & 0xFF

        # q tuşuna basıldığında programdan çıkıyoruz.
        if tus == ord("q"):
            break

        # + veya = tuşuna basıldığında filigranın saydamlığını artırıyoruz.
        # min(1.0, ...) sayesinde değer 1.0'ın üzerine çıkmıyor.
        elif tus in (ord("+"), ord("=")):
            saydamlik = min(1.0, saydamlik + 0.05)

        # - tuşuna basıldığında filigranın saydamlığını azaltıyoruz.
        # max(0.0, ...) sayesinde değer sıfırın altına düşmüyor.
        elif tus == ord("-"):
            saydamlik = max(0.0, saydamlik - 0.05)

        # w tuşuna basıldığında parlaklık değerini 5 artırıyoruz.
        # En fazla 100 olmasına izin veriyoruz.
        elif tus == ord("w"):
            parlaklik = min(100, parlaklik + 5)

        # s tuşuna basıldığında parlaklık değerini 5 azaltıyoruz.
        # En düşük değer -100 olabilir.
        elif tus == ord("s"):
            parlaklik = max(-100, parlaklik - 5)

        # k tuşuna basıldığında o an ekranda bulunan görüntüyü kaydediyoruz.
        elif tus == ord("k"):

            # Kayıt klasörü yoksa oluşturuyoruz.
            # exist_ok=True sayesinde klasör zaten varsa hata oluşmuyor.
            os.makedirs("ciktilar", exist_ok=True)

            # Her görüntünün farklı isimle kaydedilmesi için sayaç kullanıyoruz.
            # zfill(3) sayının başına gerektiğinde sıfır ekleyerek 3 basamaklı yapar.
            ad = "ciktilar/filigranli_" + str(sayac).zfill(3) + ".jpg"

            # Filigran eklenmiş son görüntüyü belirlediğimiz dosya yoluna kaydediyoruz.
            cv2.imwrite(ad, sonuc)

            # Görüntünün kaydedildiğini kullanıcıya bildiriyoruz.
            print("  [✓] Kaydedildi: " + ad)

            # Bir sonraki kayıt için sayacı artırıyoruz.
            sayac += 1

    # Döngüden çıkıldığında kamera veya video bağlantısını serbest bırakıyoruz.
    kap.release()

    # Açık olan OpenCV pencerelerini kapatıyoruz.
    cv2.destroyAllWindows()


# Bu kontrol sayesinde dosya doğrudan çalıştırıldığında program başlatılır.
if __name__ == "__main__":

    # 0 parametresiyle varsayılan bilgisayar kamerasını kullanarak filigran uygulamasını başlatıyoruz.
    canli_filigran(0)
