# Invisibility Cloak Project

import cv2
import numpy as np
import time

# Start webcam
video = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # use 1 or 2 if default cam doesn't work
time.sleep(3)

# Capture the background
for i in range(60):
    check, background = video.read()
background = np.flip(background, axis=1)

while video.isOpened():
    check, img = video.read()
    if not check:
        break

    img = np.flip(img, axis=1)

    # Convert from BGR to HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # ----- Adjusted HSV ranges for RED -----
    lower_red1 = np.array([0, 100, 40])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([160, 100, 40])
    upper_red2 = np.array([180, 255, 255])

    # Create masks
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = mask1 + mask2

    # Clean the mask
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8))

    # Inverse mask
    mask_inv = cv2.bitwise_not(mask)

    # Apply masks
    res1 = cv2.bitwise_and(img, img, mask=mask_inv)       # parts without cloak
    res2 = cv2.bitwise_and(background, background, mask=mask)  # cloak parts
    final = cv2.addWeighted(res1, 1, res2, 1, 0)

    # Show windows
    cv2.imshow("Invisibility Cloak", final)
    cv2.imshow("Red Mask (Debug)", mask)   # shows what red areas are detected

    # Press 'c' to close
    key = cv2.waitKey(1) & 0xFF
    if key == ord('c'):
       break

video.release()
cv2.destroyAllWindows()