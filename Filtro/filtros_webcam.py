# Usando WebCam

import cv2

vc = cv2.VideoCapture(0)

while True:
    ret, frame = vc.read()
    if not ret:
        break

    imgb = cv2.blur(frame, (2, 2))
    imgc = cv2.Canny(imgb, 0, 100)

    cv2.imshow("Original", frame)
    cv2.imshow("Filtrada", imgc)

    if cv2.waitKey(1) & 0xFF == 27:
        break

vc.release()
cv2.destroyAllWindows()
