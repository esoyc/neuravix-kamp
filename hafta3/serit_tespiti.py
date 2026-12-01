import cv2
import numpy as np

cap = cv2.VideoCapture("surus.mp4")

fps = cap.get(cv2.CAP_PROP_FPS)

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter("seritli_video.mp4",
                      fourcc, fps, (640, 480))

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))

    # Gri tonlamaya cevirme
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Bulaniklastirma
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Kenar tespiti
    edges = cv2.Canny(blur, 50, 150)

    # Yamuk bolge maskesi
    mask = np.zeros_like(edges)

    points = np.array([
        [(110, 342), (270, 140),
         (390, 140), (590, 342)]
    ], dtype=np.int32)

    cv2.fillPoly(mask, points, 255)

    # Maskeleme
    masked_edges = cv2.bitwise_and(edges, mask)

    # Cizgileri tespit etme
    lines = cv2.HoughLinesP(
        masked_edges,
        1,
        np.pi / 180,
        30,
        minLineLength=25,
        maxLineGap=40
    )

    # Cizgileri orijinal kareye cizme
    if lines is not None:

        for line in lines:

            x1, y1, x2, y2 = line.flatten()

            # Cizginin egimini hesaplama
            if x2 != x1:

                slope = (y2 - y1) / (x2 - x1)

                # Yatay cizgileri eleme
                if abs(slope) > 0.4:

                    cv2.line(frame, (x1, y1), (x2, y2),
                             (0, 255, 0), 3)

    # Videoyu kaydetme
    out.write(frame)

    cv2.imshow("Serit Tespiti", frame)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()