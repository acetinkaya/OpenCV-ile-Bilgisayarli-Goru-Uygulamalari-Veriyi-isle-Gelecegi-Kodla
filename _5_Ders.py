import os # Dosya ve klasör işlemlerini gerçekleştirmek için kullanılır.

import cv2  # Görüntü işleme işlemleri için OpenCV kütüphanesi
import numpy as np # Diziler oluşturmak ve sayısal işlemler yapmak için kullanılır.


# Kameradan veya videodan gelen görüntüye çeşitli görüntü işleme işlemleri uyguluyoruz.
def islem_uygula(kare):

    # Renkli görüntüyü gri tonlamalı hale getiriyoruz.
    # Böylece kenar tespiti sırasında renkler yerine parlaklık değerleri kullanılır.
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)

    # Görüntüdeki küçük gürültüleri azaltmak için Gaussian Blur uyguluyoruz.
    # (5, 5) kullanılan bulanıklaştırma filtresinin boyutunu belirtir.
    gri = cv2.GaussianBlur(gri, (5, 5), 0)

    # Görüntüdeki kenarları bulmak için Canny algoritmasını kullanıyoruz.
    # 80 ve 160 değerleri kenar tespitinde kullanılan eşik değerleridir.
    kenar = cv2.Canny(gri, 80, 160)

    # Orijinal görüntüyle aynı boyutlarda, başlangıçta siyah bir görüntü oluşturuyoruz.
    renkli_kenar = np.zeros_like(kare)

    # Bulduğumuz kenarları yeni görüntünün yeşil kanalına yerleştiriyoruz.
    # Böylece kenarlar yeşil renkte görünür.
    renkli_kenar[:, :, 1] = kenar

    # Orijinal görüntü ile yeşil kenar görüntüsünü birleştiriyoruz.
    # Böylece hem görüntüyü hem de tespit edilen kenarları aynı anda görebiliyoruz.
    return cv2.addWeighted(kare, 0.85, renkli_kenar, 0.9, 0)


# Görüntü kaynağından belirli bir süre boyunca kare alıp işlenmiş video olarak kaydediyoruz.
def kaydet(kaynak=0, sure_sn=10, cikti="ciktilar/islenmis_video.mp4"):

    # VideoCapture ile kamera veya video kaynağını açıyoruz.
    kap = cv2.VideoCapture(kaynak)

    # Belirtilen kaynak açılamazsa örnek video dosyasını açmayı deniyoruz.
    if not kap.isOpened():
        print("[!] Kaynak açılamadı, video dosyası deneniyor...")
        kap = cv2.VideoCapture("veri/video/ornek.mp4")

        # Video dosyası da açılamazsa programdan çıkıyoruz.
        if not kap.isOpened():
            print("[!] Hiçbir görüntü kaynağı bulunamadı.")
            return

    # Görüntü kaynağının genişlik bilgisini alıyoruz.
    genislik = int(kap.get(cv2.CAP_PROP_FRAME_WIDTH))

    # Görüntü kaynağının yükseklik bilgisini alıyoruz.
    yukseklik = int(kap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Videonun saniyede kaç kare gösterdiğini öğreniyoruz.
    fps = kap.get(cv2.CAP_PROP_FPS)

    # FPS bilgisi geçersiz veya çok düşükse varsayılan olarak 20 FPS kullanıyoruz.
    if not fps or fps <= 1:
        fps = 20.0

    # Kayıt yapılacak klasör henüz yoksa otomatik olarak oluşturuyoruz.
    os.makedirs(os.path.dirname(cikti), exist_ok=True)

    # MP4 formatında video kaydetmek için kullanılacak kodeği belirliyoruz.
    kodek = cv2.VideoWriter_fourcc(*"mp4v")

    # VideoWriter ile yeni video dosyasını oluşturuyoruz.
    # Kaynak videonun FPS ve çözünürlük bilgilerini kullanıyoruz.
    yazici = cv2.VideoWriter(cikti, kodek, fps, (genislik, yukseklik))

    # Video dosyası oluşturulamadıysa hata verip kaynak bağlantısını kapatıyoruz.
    if not yazici.isOpened():
        print("[!] Yazıcı açılamadı. 'XVID' + .avi deneyin.")
        kap.release()
        return

    # Kaydedilecek toplam kare sayısını hesaplıyoruz.
    # Örneğin 20 FPS ve 10 saniye için 200 kare kaydedilir.
    hedef_kare = int(fps * sure_sn)

    # Kayıt başlamadan önce video hakkındaki bilgileri ekrana yazdırıyoruz.
    print("\n    ------------------------------------------------------\n"
          + "     KAYIT BAŞLIYOR\n"
          + "       Çözünürlük : " + str(genislik) + " x " + str(yukseklik) + "\n"
          + "       FPS        : " + format(fps, ".1f") + "\n"
          + "       Süre       : ~" + str(sure_sn) + " sn  ("
          + str(hedef_kare) + " kare)\n"
          + "       Dosya      : " + cikti + "\n"
          + "       'q' ile erken bitirebilirsiniz.\n"
          + "    ------------------------------------------------------\n")

    # Kaç karenin işlendiğini takip etmek için sayaç oluşturuyoruz.
    sayac = 0

    # Hedeflenen kare sayısına ulaşana kadar görüntü almaya devam ediyoruz.
    while sayac < hedef_kare:

        # Kamera veya video kaynağından yeni bir kare alıyoruz.
        ok, kare = kap.read()

        # Görüntü alınamadığında döngüyü sonlandırıyoruz.
        if not ok:
            break

        # Aldığımız görüntüye gri tonlama, bulanıklaştırma ve kenar tespiti uyguluyoruz.
        islenmis = islem_uygula(kare)

        # Görüntünün sağ üst tarafına kırmızı renkte küçük bir daire çiziyoruz.
        # Bu işaret kayıt işleminin devam ettiğini gösterir.
        cv2.circle(islenmis, (genislik - 34, 30), 10, (0, 0, 255), -1)

        # Dairenin yanına REC yazısını ekliyoruz.
        cv2.putText(islenmis, "REC", (genislik - 100, 38),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # İşlenmiş görüntüyü video dosyasına bir kare olarak ekliyoruz.
        yazici.write(islenmis)

        # Bir kare daha işlendiği için sayacı artırıyoruz.
        sayac += 1

        # Tamamlanan kayıt oranını hesaplıyoruz.
        oran = sayac / hedef_kare

        # İlerleme çubuğunun kaç karakterinin dolu olması gerektiğini buluyoruz.
        dolu = int(oran * 30)

        # Kayıt ilerlemesini terminal ekranında gösteriyoruz.
        # \r sayesinde her seferinde yeni satır açmak yerine aynı satırı güncelliyoruz.
        print("\r  [" + "#" * dolu + "." * (30 - dolu) + "] "
              + format(oran * 100, "5.1f") + "%",
              end="", flush=True)

        # İşlenmiş görüntüyü kayıt devam ederken ekranda da gösteriyoruz.
        cv2.imshow("Kayit ediliyor... ('q' ile bitir)", islenmis)

        # Kullanıcı q tuşuna basarsa kayıt işlemini erken bitiriyoruz.
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # Kayıt tamamlandığında kamera veya video bağlantısını serbest bırakıyoruz.
    kap.release()

    # VideoWriter bağlantısını kapatıyoruz.
    # Böylece video dosyasının düzgün şekilde tamamlanmasını sağlıyoruz.
    yazici.release()

    # Açık olan OpenCV pencerelerini kapatıyoruz.
    cv2.destroyAllWindows()

    # Kaydedilen video dosyasının boyutunu MB cinsinden hesaplıyoruz.
    boyut_mb = os.path.getsize(cikti) / (1024 * 1024)

    # Kaydedilen dosyanın konumunu, boyutunu ve toplam kare sayısını gösteriyoruz.
    print("\n\n  [✓] Tamamlandı: " + cikti + "  ("
          + format(boyut_mb, ".2f") + " MB, " + str(sayac) + " kare)")


# Bu dosya doğrudan çalıştırıldığında kayıt fonksiyonunu başlatıyoruz.
if __name__ == "__main__":

    # 0 bilgisayarın varsayılan kamerasını, 10 ise kayıt süresini saniye cinsinden belirtir.
    kaydet(kaynak=0, sure_sn=10)
