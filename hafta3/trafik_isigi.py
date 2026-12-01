import cv2
import numpy as np

dosyalar = ["kirmizi.jpg", "sari.jpg", "yesil.jpg"]

for dosya in dosyalar:

    img = cv2.imread(dosya)

    if img is None:
        print(dosya, "okunamadi.")
        continue

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Kirmizi renk maskeleri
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

    # Sari renk maskesi
    sari_mask = cv2.inRange(
        hsv,
        np.array([20, 100, 100]),
        np.array([35, 255, 255])
    )

    # Yesil renk maskesi
    yesil_mask = cv2.inRange(
        hsv,
        np.array([40, 100, 100]),
        np.array([90, 255, 255])
    )

    # Piksel sayilari
    kirmizi_sayi = cv2.countNonZero(kirmizi_mask)
    sari_sayi = cv2.countNonZero(sari_mask)
    yesil_sayi = cv2.countNonZero(yesil_mask)

    # Renk tespiti
    if kirmizi_sayi == 0 and sari_sayi == 0 and yesil_sayi == 0:
        renk = "Renk tespit edilemedi"

    elif kirmizi_sayi >= sari_sayi and kirmizi_sayi >= yesil_sayi:
        renk = "Kirmizi"

    elif sari_sayi >= kirmizi_sayi and sari_sayi >= yesil_sayi:
        renk = "Sari"

    else:
        renk = "Yesil"

    print("Dosya:", dosya)
    print("Kirmizi piksel:", kirmizi_sayi)
    print("Sari piksel:", sari_sayi)
    print("Yesil piksel:", yesil_sayi)
    print("Tespit edilen renk:", renk)
    print("-------------------------")

    cv2.imshow("Orijinal", img)
    cv2.imshow("Kirmizi Maske", kirmizi_mask)
    cv2.imshow("Sari Maske", sari_mask)
    cv2.imshow("Yesil Maske", yesil_mask)

    cv2.waitKey(0)
    cv2.destroyAllWindows()