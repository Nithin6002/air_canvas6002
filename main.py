import numpy as np
import cv2
from collections import deque

# ================= SETTINGS =================
WINDOW_TRACK = "Tracking"
WINDOW_PAINT = "Paint"
WINDOW_MASK = "Mask"

# Fixed HSV for BLUE (works instantly)
LOWER_HSV = np.array([90, 120, 70])
UPPER_HSV = np.array([130, 255, 255])

# ================= DATA =================
bpoints = [deque(maxlen=1024)]
gpoints = [deque(maxlen=1024)]
rpoints = [deque(maxlen=1024)]
ypoints = [deque(maxlen=1024)]

blue_i = green_i = red_i = yellow_i = 0

colors = [(255,0,0), (0,255,0), (0,0,255), (0,255,255)]
colorIndex = 0

kernel = np.ones((5,5), np.uint8)

# ================= CANVAS =================
paint = np.ones((471,636,3), dtype=np.uint8) * 255

def draw_buttons(img):
    cv2.rectangle(img, (40,1), (140,65), (122,122,122), -1)
    cv2.rectangle(img, (160,1), (255,65), colors[0], -1)
    cv2.rectangle(img, (275,1), (370,65), colors[1], -1)
    cv2.rectangle(img, (390,1), (485,65), colors[2], -1)
    cv2.rectangle(img, (505,1), (600,65), colors[3], -1)

    cv2.putText(img, "CLEAR", (49,33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 2)
    cv2.putText(img, "BLUE", (185,33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 2)
    cv2.putText(img, "GREEN", (298,33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 2)
    cv2.putText(img, "RED", (420,33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 2)
    cv2.putText(img, "YELLOW", (520,33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150,150,150), 2)

draw_buttons(paint)

# ================= CAMERA =================
cap = cv2.VideoCapture(0)
prev_center = None

# ================= MAIN LOOP =================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    draw_buttons(frame)

    # ===== MASK =====
    mask = cv2.inRange(hsv, LOWER_HSV, UPPER_HSV)

    # Improve mask
    mask = cv2.GaussianBlur(mask, (5,5), 0)
    mask = cv2.erode(mask, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=2)

    # ===== CONTOURS =====
    contours, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    center = None

    if contours:
        cnt = max(contours, key=cv2.contourArea)

        # Ignore noise
        if cv2.contourArea(cnt) > 1000:
            ((x, y), radius) = cv2.minEnclosingCircle(cnt)
            M = cv2.moments(cnt)

            if M["m00"] != 0:
                center = (int(M["m10"]/M["m00"]), int(M["m01"]/M["m00"]))

                # ===== SMOOTHING =====
                if prev_center is not None:
                    center = (
                        int((center[0] + prev_center[0]) / 2),
                        int((center[1] + prev_center[1]) / 2)
                    )
                prev_center = center

                # Draw tracking circle
                cv2.circle(frame, (int(x), int(y)), int(radius), (0,255,255), 2)

                # ===== BUTTON ACTIONS =====
                if center[1] <= 65:
                    if 40 <= center[0] <= 140:
                        bpoints = [deque(maxlen=1024)]
                        gpoints = [deque(maxlen=1024)]
                        rpoints = [deque(maxlen=1024)]
                        ypoints = [deque(maxlen=1024)]
                        blue_i = green_i = red_i = yellow_i = 0
                        paint[67:,:,:] = 255

                    elif 160 <= center[0] <= 255:
                        colorIndex = 0
                    elif 275 <= center[0] <= 370:
                        colorIndex = 1
                    elif 390 <= center[0] <= 485:
                        colorIndex = 2
                    elif 505 <= center[0] <= 600:
                        colorIndex = 3

                else:
                    if colorIndex == 0:
                        bpoints[blue_i].appendleft(center)
                    elif colorIndex == 1:
                        gpoints[green_i].appendleft(center)
                    elif colorIndex == 2:
                        rpoints[red_i].appendleft(center)
                    elif colorIndex == 3:
                        ypoints[yellow_i].appendleft(center)

    else:
        # New stroke
        bpoints.append(deque(maxlen=1024)); blue_i += 1
        gpoints.append(deque(maxlen=1024)); green_i += 1
        rpoints.append(deque(maxlen=1024)); red_i += 1
        ypoints.append(deque(maxlen=1024)); yellow_i += 1

    # ===== DRAW LINES =====
    all_points = [bpoints, gpoints, rpoints, ypoints]

    for i in range(4):
        for j in range(len(all_points[i])):
            for k in range(1, len(all_points[i][j])):
                if all_points[i][j][k-1] is None or all_points[i][j][k] is None:
                    continue
                cv2.line(frame, all_points[i][j][k-1], all_points[i][j][k], colors[i], 2)
                cv2.line(paint, all_points[i][j][k-1], all_points[i][j][k], colors[i], 2)

    # ===== SHOW =====
    cv2.imshow(WINDOW_TRACK, frame)
    cv2.imshow(WINDOW_PAINT, paint)
    cv2.imshow(WINDOW_MASK, mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()