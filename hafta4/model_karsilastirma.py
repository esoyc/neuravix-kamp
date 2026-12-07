
import cv2
import time
from ultralytics import YOLO

modeller = ["../yolo26n.pt", "../yolo26s.pt"]

for model_dosyasi in modeller:

    print("\nTest edilen model:", model_dosyasi)

    model = YOLO(model_dosyasi)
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

    # Modeli ölçüm öncesinde ısıt
    ret, frame = cap.read()

    if not ret:
        cap.release()
        continue

    model(frame, conf=0.5, classes=[0, 2, 9, 11],
          verbose=False)

    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        baslangic = time.perf_counter()

        # Nesne tespiti
        results = model(
            frame,
            conf=0.5,
            classes=[0, 2, 9, 11],
            verbose=False
        )

        bitis = time.perf_counter()

        sure = bitis - baslangic
        fps = 1 / sure

        toplam_sure += sure
        kare_sayisi += 1

        # Nesneleri işle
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

        # Model adı ve FPS
        cv2.rectangle(frame, (10, 10), (350, 55),
                      (0, 0, 0), -1)

        cv2.putText(
            frame,
            f"{model_dosyasi[3:]} | FPS: {fps:.1f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (0, 255, 255), 2
        )

        cv2.imshow("Model Karsilastirma", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    # Test sonuçları
    print("------------------------------")
    print("Model:", model_dosyasi)
    print("Islenen kare sayisi:", kare_sayisi)

    if toplam_sure > 0:
        print(f"Ortalama FPS: {kare_sayisi / toplam_sure:.2f}")
        print(f"Toplam tespit suresi: {toplam_sure:.2f} saniye")

    for nesne, adet in toplam_tespit.items():
        print(f"{nesne}: {adet}")

    print("------------------------------")
