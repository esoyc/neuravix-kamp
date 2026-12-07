
import cv2
import time
from ultralytics import YOLO

# Modeli sabit tut
model = YOLO("../yolo26n.pt")

# Test edilecek güven eşikleri
guven_esikleri = [0.25, 0.50, 0.75]

for esik in guven_esikleri:

    print("\nTest edilen guven esigi:", esik)

    cap = cv2.VideoCapture("trafik.mp4")

    if not cap.isOpened():
        print("Video acilamadi.")
        continue

    toplam_sure = 0
    kare_sayisi = 0

    toplam_tespit = {
        "person": 0,
        "car": 0,
        "traffic light": 0,
        "stop sign": 0
    }

    # Ölçüm öncesinde modeli ısıt
    ret, frame = cap.read()

    if not ret:
        cap.release()
        continue

    model(frame, conf=esik, classes=[0, 2, 9, 11],
          verbose=False)

    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        baslangic = time.perf_counter()

        # Belirlenen güven eşiği ile nesne tespiti
        results = model(
            frame,
            conf=esik,
            classes=[0, 2, 9, 11],
            verbose=False
        )

        bitis = time.perf_counter()

        sure = bitis - baslangic
        fps = 1 / sure

        toplam_sure += sure
        kare_sayisi += 1

        for box in results[0].boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            sinif_id = int(box.cls[0])
            guven = float(box.conf[0])

            nesne_adi = model.names[sinif_id]

            toplam_tespit[nesne_adi] += 1

            cv2.rectangle(
                frame, (x1, y1), (x2, y2),
                (0, 255, 0), 2
            )

            etiket = f"{nesne_adi} {guven:.2f}"

            cv2.putText(
                frame, etiket,
                (x1, max(15, y1 - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (0, 255, 0), 2
            )

        # Güven eşiğini ve FPS değerini göster
        cv2.rectangle(frame, (10, 10), (380, 90),
                      (0, 0, 0), -1)

        cv2.putText(
            frame, f"Guven Esigi: {esik:.2f}",
            (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (0, 255, 255), 2
        )

        cv2.putText(
            frame, f"FPS: {fps:.1f}",
            (20, 75), cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (0, 255, 255), 2
        )

        cv2.imshow("Guven Esigi Karsilastirma", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    # Test sonuçları
    print("------------------------------")
    print("Guven esigi:", esik)
    print("Islenen kare sayisi:", kare_sayisi)

    if toplam_sure > 0:
        print(f"Ortalama FPS: {kare_sayisi / toplam_sure:.2f}")
        print(f"Toplam tespit suresi: {toplam_sure:.2f} saniye")

    for nesne, adet in toplam_tespit.items():
        print(f"{nesne}: {adet}")

    print("Toplam tespit:", sum(toplam_tespit.values()))
    print("------------------------------")
