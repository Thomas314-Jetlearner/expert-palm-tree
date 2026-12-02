import cv2

cap = cv2.VideoCapture(0)
size = 20

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(cv2.flip(frame, 1), (640, 480))
    small = cv2.resize(frame, (640//size, 480//size))
    lego = cv2.resize(small, (640, 480), 
                      interpolation = cv2.INTER_NEAREST)

    for y in range(0,480,size):
        for x in range(0,640,size):
            colour = tuple(map(int, lego[y,x]))
            light = tuple(min(c + 40,255) for c in colour)

            cv2.rectangle(lego, (x,y), (x+size - 1, y + size - 1), (30,30,30))
            cv2.circle(lego, (x + size//2, y + size//2), size//3, light, -1)

    cv2.imshow("LEGO camera", lego)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()