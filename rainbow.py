import cv2
import numpy as np

cap = cv2.VideoCapture(0)
ret, prev = cap.read()
prev = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)

trail = np.zeros((*prev.shape, 3), np.uint8)
hue = 0

while True:
    success, frame = cap.read()
    if not success:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    diff = cv2.absdiff(prev, gray)
    _, mask = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)

    rainbow = np.full_like(frame, (hue, 255, 255))
    rainbow = cv2.cvtColor(rainbow, cv2.COLOR_HSV2BGR)

    trail = cv2.addWeighted(trail, 0.92, trail, 0, 0)
    trail[mask > 0] = rainbow[mask > 0]

    output = cv2.addWeighted(frame, 1, trail, 0.8, 0)
    cv2.imshow('RAINBOW MOTION !!!', output)

    prev = gray
    hue = (hue + 3) % 180

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()