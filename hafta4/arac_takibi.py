import cv2
import numpy as np
import time
from ultralytics import YOLO


# Trafik ışığının rengini belirleyen fonksiyon
def renk_tespit(img):

    if img.size == 0:
        return "Bilinmiyor"

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Kırmızı renk maskeleri
    kirmizi1 = cv2.inRange(
        hsv,
        np.array([0, 100, 100]),
        np.array([10, 255, 255])
    )

    kirmizi2 = cv2.inRange(
        hsv,
        np.array([170, 100, 100]),
        np.array([179, 255, 255])
    )

    kirmizi_mask = cv2.bitwise_or(kirmizi1, kirmizi2)

    # Sarı renk maskesi
    sari_mask = cv2.inRange(
        hsv,
        np.array([20, 100, 100]),
        np.array([35, 255, 255])
    )

    # Yeşil renk maskesi
    yesil_mask = cv2.inRange(
        hsv,
        np.array([40, 100, 100]),
        np.array([90, 255, 255])
    )

    # Piksel sayıları
    kirmizi_sayi = cv2.countNonZero(kirmizi_mask)
    sari_sayi = cv2.countNonZero(sari_mask)
    yesil_sayi = cv2.countNonZero(yesil_mask)

    # Renk tespiti
    if kirmizi_sayi == 0 and sari_sayi == 0 and yesil_sayi == 0:
        return "Bilinmiyor"

    elif kirmizi_sayi >= sari_sayi and kirmizi_sayi >= yesil_sayi:
        return "Kirmizi"

    elif sari_sayi >= kirmizi_sayi and sari_sayi >= yesil_sayi:
        return "Sari"

    else:
        return "Yesil"


# Hazır YOLO modelini yükle
model = YOLO("../yolo26n.pt")

# Videoyu aç
cap = cv2.VideoCapture("trafik.mp4")

# Orijinal videonun özelliklerini al
video_fps = cap.get(cv2.CAP_PROP_FPS)
genislik = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
yukseklik = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Çıktı videosunu oluştur
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter(
    "trafik_sonuc.mp4",
    fourcc,
    video_fps,
    (genislik, yukseklik)
)

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    baslangic = time.perf_counter()

    # Çizim yapılmamış orijinal kareyi sakla
    orijinal_frame = frame.copy()

    # Nesne tespiti, filtreleme ve takip
    results = model.track(frame, persist=True, conf=0.5,
                        classes=[0, 2, 9, 11], verbose=False)

    # Her kare için nesne sayaçlarını sıfırla
    sayac = {
        "person": 0,
        "car": 0,
        "traffic light": 0,
        "stop sign": 0
    }

    # Tespit edilen nesneleri işle
    for box in results[0].boxes:

        x1, y1, x2, y2 = map(int, box.xyxy[0])
        sinif_id = int(box.cls[0])
        guven = float(box.conf[0])

        nesne_adi = model.names[sinif_id]

        # Nesne sayısını artır
        sayac[nesne_adi] += 1

        # Varsayılan kutu rengi ve etiket
        kutu_rengi = (0, 255, 0)
        etiket = f"{nesne_adi} {guven:.2f}"

        # Otomobillerin takip ID'sini al
        if nesne_adi == "car" and box.id is not None:
            takip_id = int(box.id[0])
            etiket = f"{nesne_adi} {guven:.2f} - ID: {takip_id}"

        # Trafik ışığı ise renk tespiti yap
        if nesne_adi == "traffic light":

            # Trafik ışığını orijinal kareden kırp
            roi = orijinal_frame[y1:y2, x1:x2]

            # HSV ile ışığın rengini belirle
            renk = renk_tespit(roi)

            etiket = f"{nesne_adi} {guven:.2f} - {renk}"

            # Tespit edilen renge göre kutu rengini değiştir
            if renk == "Kirmizi":
                kutu_rengi = (0, 0, 255)

            elif renk == "Sari":
                kutu_rengi = (0, 255, 255)

            elif renk == "Yesil":
                kutu_rengi = (0, 255, 0)

            else:
                kutu_rengi = (128, 128, 128)

        # Nesnenin etrafına kutu çiz
        cv2.rectangle(frame, (x1, y1), (x2, y2),
                      kutu_rengi, 2)

        # Nesne etiketini yaz
        cv2.putText(frame, etiket, (x1, max(15, y1 - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                    kutu_rengi, 2)

    # FPS hesapla
    bitis = time.perf_counter()
    fps = 1 / (bitis - baslangic)

    # Yarı saydam sayaç arka planı
    overlay = frame.copy()

    cv2.rectangle(overlay, (10, 10), (230, 170),
                (0, 0, 0), -1)

    frame = cv2.addWeighted(overlay, 0.55, frame, 0.45, 0)

    cv2.putText(frame, f"FPS: {fps:.1f}", (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 255, 255), 2)

    # Nesne sayılarını ekrana yaz
    y = 65

    for nesne, adet in sayac.items():

        cv2.putText(frame, f"{nesne}: {adet}", (20, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 255, 255), 2)

        y += 30

    # İşlenmiş kareyi videoya kaydet
    out.write(frame)

    # İşlenmiş kareyi göster
    cv2.imshow("YOLO Arac Takibi", frame)

    # Q tuşuna basılırsa çık
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("Islenmis video kaydedildi: trafik_sonuc.mp4")