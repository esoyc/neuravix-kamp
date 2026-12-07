import cv2
import time
from ultralytics import YOLO

# Hazır YOLO modelini yükle
model = YOLO("../yolo26n.pt")

# Videoyu aç
cap = cv2.VideoCapture("trafik.mp4")

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    baslangic = time.perf_counter()

    # Nesne tespiti yap
    results = model(frame, conf=0.5, classes=[0, 2, 9, 11], verbose=False)
    # Güven eşiğini 0,50 olarak belirler.
    # Sadece insan, otomobil, trafik ışığı ve dur levhasını seçer.
    # Terminalde her kare için ayrıntılı sonuç yazdırmaz.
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
        # Tespit edilen nesnenin sayısını artır
        sayac[nesne_adi] += 1

        # Nesnenin etrafına kutu çiz
        cv2.rectangle(frame, (x1, y1), (x2, y2),
                      (0, 255, 0), 2)

        # Nesne adını ve güven skorunu yaz
        etiket = f"{nesne_adi} {guven:.2f}"

        cv2.putText(frame, etiket, (x1, max(15, y1 - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                    (0, 255, 0), 2)

    # FPS hesapla
    bitis = time.perf_counter()
    fps = 1 / (bitis - baslangic)

    # FPS ve sayaç bilgileri için arka plan
    cv2.rectangle(frame, (10, 10), (230, 170), (0, 0, 0), -1)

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

    # İşlenmiş kareyi göster
    cv2.imshow("YOLO Filtreleme ve Sayma", frame)

    # Q tuşuna basılırsa çık
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()