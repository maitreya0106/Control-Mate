import cv2
import mediapipe as mp
import time
import numpy as np
from ctypes import cast, POINTER
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL

INDEX_FINGER_IDX = 8
THUMB_IDX = 4
VOLUME_UPDATE_INTERVAL = 15

# Initialize volume control for Windows using pycaw
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
volumeRange = volume.GetVolumeRange()  # (-65.25, 0.0)
minVol, maxVol = volumeRange[0], volumeRange[1]

# Opening camera (0 for the default camera)
videoCap = cv2.VideoCapture(0)
lastFrameTime = 0
frame = 0
max_diff = 0
min_diff = 100000

# Hand detection setup
handSolution = mp.solutions.hands
hands = handSolution.Hands()

# Initialize volume bar variables
volBar = 400
volPercent = 0

while True:
    frame += 1
    # Reading image
    success, img = videoCap.read()

    if success:
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # FPS calculations
        thisFrameTime = time.time()
        fps = 1 / (thisFrameTime - lastFrameTime)
        lastFrameTime = thisFrameTime

        # Write FPS on image
        cv2.putText(img, f'FPS:{int(fps)}',
                    (20, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Recognize hands
        recHands = hands.process(imgRGB)

        if recHands.multi_hand_landmarks:
            for hand in recHands.multi_hand_landmarks:
                # Draw the dots for visualization
                for datapoint_id, point in enumerate(hand.landmark):
                    h, w, c = img.shape
                    x, y = int(point.x * w), int(point.y * h)
                    cv2.circle(img, (x, y), 10, (255, 0, 255), cv2.FILLED)

            if frame % VOLUME_UPDATE_INTERVAL == 0:
                thumb_y = hand.landmark[THUMB_IDX].y
                index_y = hand.landmark[INDEX_FINGER_IDX].y
                distance = thumb_y * h - index_y * h

                # Calibrate min and max difference
                min_diff = min(distance + 50, min_diff)
                max_diff = max(distance, max_diff)

                # Calculate volume percentage and adjust system volume
                volPercent = np.clip((distance / (max_diff - min_diff) * 100), 0, 100)
                volume_level = np.interp(volPercent, [0, 100], [minVol, maxVol])
                volume.SetMasterVolumeLevel(volume_level, None)

                # Map the volume percentage to the bar height
                volBar = np.interp(volPercent, [0, 100], [400, 150])

                frame = 0

        # Display volume bar on the screen
        cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)  # Outer bar frame
        cv2.rectangle(img, (50, int(volBar)), (85, 400), (0, 255, 0), cv2.FILLED)  # Filled volume bar
        cv2.putText(img, f'{int(volPercent)} %', (40, 430), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0),
                    2)  # Display percentage

        # Show the image output
        cv2.imshow("CamOutput", img)
        cv2.waitKey(1)
