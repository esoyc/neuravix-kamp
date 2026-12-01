import cv2

img = cv2.imread("resim.jpg")

img = cv2.resize(img, (640, 480))

cv2.rectangle(img, (50, 50), (250, 150), (0, 255, 0), 3)

cv2.line(img, (50, 200), (300, 200), (255, 0, 0), 3)

cv2.circle(img, (400, 150), 50, (0, 0, 255), 3)

cv2.putText(img, "NeuraVix", (50, 350),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

cv2.imwrite("resim_sonuc.jpg", img)

cv2.imshow("Sonuc", img)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Video islemleri

cap = cv2.VideoCapture("surus.mp4")

fps = cap.get(cv2.CAP_PROP_FPS)

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter("isinma_sonuc.mp4",
                      fourcc, fps, (640, 480))

frame_no = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_no += 1

    frame = cv2.resize(frame, (640, 480))

    cv2.rectangle(frame, (50, 50), (250, 150),
                  (0, 255, 0), 3)

    cv2.line(frame, (50, 200), (300, 200),
             (255, 0, 0), 3)

    cv2.circle(frame, (400, 150), 50,
               (0, 0, 255), 3)

    cv2.putText(frame, "NeuraVix", (50, 350),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (255, 255, 255), 2)

    cv2.putText(frame, f"Kare: {frame_no}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (255, 255, 255), 2)

    out.write(frame)

    cv2.imshow("Video", frame)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()