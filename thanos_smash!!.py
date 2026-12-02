# import cv2
# import numpy as np
# import random

# cap = cv2.VideoCapture(0)
# backround = None
# particals = []
# snap = False

# while True:
#     success, frame = cap.read()
#     if not success:
#         break

#     frame = cv2.resize(cv2.flip(frame, 1), (640, 480))
#     key = cv2.waitKey(1) & 0xff

#     if key == ord('b'):
#         backround = frame.copy()

#     if key == ord('s') and backround is not None:
#         snap = True
#         dust = frame.copy()

#     if snap:
#         for t in range(300):
#             x = random.randrange(640)
#             y = random.randrange(480)

#             colour = tuple(map(int, dust[y, x]))
#             particals.append([x,y,colour])

#             dust [y:y+23, x:x+12]

#         frame = dust.copy()

#         for part in particals:
#             part[0] += random.randint(1,5)
#             part[1] += random.randint(0,3)
#             cv2.circle(frame, (part[0],part[1]),2,part[2, -1])

#         particals = [part for part in particals if part[0] < 640 and part[1] >= 0]

#     if key == ord('r'):
#         snap = False
#         particals.clear()

#     cv2.imshow("thankos Snap!!", frame)

#     if key == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

            


import cv2
import numpy as np
import random

cap = cv2.VideoCapture(0)
background = None
particles = []
snap = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(cv2.flip(frame, 1), (640, 480))
    key = cv2.waitKey(1) & 0xFF

    if key == ord("b"):
        background = frame.copy()

    if key == ord("s") and background is not None:
        snap = True
        dust = frame.copy()

    if snap:
        for i in range(300):
            x = random.randrange(640)
            y = random.randrange(480)

            color = tuple(map(int, dust[y, x]))
            particles.append([x, y, color])

            dust[y:y+12, x:x+12] = background[y:y+12, x:x+12]

        frame = dust.copy()

        for p in particles:
            p[0] += random.randint(1, 5)
            p[1] -= random.randint(0, 3)
            cv2.circle(frame, (p[0], p[1]), 2, p[2], -1)

        particles = [p for p in particles if p[0] < 640 and p[1] >= 0]

        if key == ord("r"):
            snap = False
            particles.clear()

    cv2.imshow("Thanos Snap", frame)

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()