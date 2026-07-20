"""
Virtual Mouse Controller
Dashboard Compatible Version
OpenCV + MediaPipe + PyAutoGUI
"""

import time
import threading

import cv2
import numpy as np
import mediapipe as mp
import pyautogui


# ================= CONFIG =================

CAM_INDEX = 0
CAM_WIDTH = 640
CAM_HEIGHT = 480

FRAME_REDUCTION = 100
SMOOTHENING = 5

CLICK_DISTANCE_PX = 35
CLICK_COOLDOWN = 0.35

CURSOR_HAND = "Right"
SCROLL_HAND = "Left"

SCROLL_SENSITIVITY = 2.2
SCROLL_DEADZONE_PX = 4
SCROLL_MAX_STEP = 60
SCROLL_INVERT = False


pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

SCREEN_W, SCREEN_H = pyautogui.size()



# ================= CAMERA =================

class LatestFrameCamera:

    def __init__(self, index=0, width=640, height=480):

        self.cap = cv2.VideoCapture(
            index,
            cv2.CAP_DSHOW
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            width
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            height
        )


        self.lock = threading.Lock()

        self.frame = None

        self.running = True


        self.thread = threading.Thread(
            target=self.update,
            daemon=True
        )

        self.thread.start()



    def update(self):

        while self.running:

            success, frame = self.cap.read()

            if success:

                with self.lock:
                    self.frame = frame

            else:
                time.sleep(0.01)



    def read(self):

        with self.lock:

            if self.frame is None:
                return None

            return self.frame.copy()



    def release(self):

        self.running = False

        self.thread.join(timeout=1)

        if self.cap.isOpened():

            self.cap.release()





# ================= HAND MOUSE CONTROLLER =================

class HandMouseController:


    def __init__(self):

        self.camera = LatestFrameCamera(
            CAM_INDEX,
            CAM_WIDTH,
            CAM_HEIGHT
        )


        mp_hands = mp.solutions.hands


        self.hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            model_complexity=0,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )


        self.mp_draw = mp.solutions.drawing_utils
        self.mp_hands = mp_hands


        self.prev_x = 0
        self.prev_y = 0


        self.is_clicking = False
        self.last_click_time = 0


        self.prev_scroll_y = None





    # ================= CURSOR MAP =================

    def _map_to_screen(self,x,y,w,h):

        screen_x = np.interp(
            x,
            (FRAME_REDUCTION,w-FRAME_REDUCTION),
            (0,SCREEN_W)
        )


        screen_y = np.interp(
            y,
            (FRAME_REDUCTION,h-FRAME_REDUCTION),
            (0,SCREEN_H)
        )


        return screen_x,screen_y





    # ================= SMOOTH =================

    def _smooth(self,x,y):

        smooth_x = self.prev_x + (
            x-self.prev_x
        )/SMOOTHENING


        smooth_y = self.prev_y + (
            y-self.prev_y
        )/SMOOTHENING


        self.prev_x = smooth_x
        self.prev_y = smooth_y


        return smooth_x,smooth_y





    # ================= CLICK =================

    def _handle_click(self,thumb,index):

        distance = np.hypot(
            thumb[0]-index[0],
            thumb[1]-index[1]
        )


        now=time.time()


        if distance < CLICK_DISTANCE_PX:


            if (
                not self.is_clicking and
                now-self.last_click_time > CLICK_COOLDOWN
            ):

                pyautogui.click()

                self.last_click_time = now

                self.is_clicking=True


        else:

            self.is_clicking=False



        return distance





    # ================= SCROLL =================

    def _handle_scroll(self,hand,height):

        wrist_y = (
            hand.landmark[0].y *
            height
        )


        if self.prev_scroll_y is None:

            self.prev_scroll_y=wrist_y

            return



        delta = (
            self.prev_scroll_y -
            wrist_y
        )


        self.prev_scroll_y=wrist_y



        if abs(delta)<SCROLL_DEADZONE_PX:

            return



        amount = delta*SCROLL_SENSITIVITY


        amount=max(
            -SCROLL_MAX_STEP,
            min(
                SCROLL_MAX_STEP,
                amount
            )
        )


        if SCROLL_INVERT:

            amount=-amount


        pyautogui.scroll(
            int(amount)
        )





    # ================= PROCESS FRAME =================

    def process_frame(self):


        frame=self.camera.read()


        if frame is None:

            return None,"No Camera"



        frame=cv2.flip(frame,1)


        h,w,_=frame.shape



        rgb=cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        results=self.hands.process(rgb)



        gesture="No Hand"


        cursor_hand=None
        scroll_hand=None



        if results.multi_hand_landmarks:


            for hand,info in zip(
                results.multi_hand_landmarks,
                results.multi_handedness
            ):


                label=info.classification[0].label


                if label==CURSOR_HAND:

                    cursor_hand=hand


                elif label==SCROLL_HAND:

                    scroll_hand=hand





        # RIGHT HAND CONTROL

        if cursor_hand:


            lm=cursor_hand.landmark


            index_px=(
                int(lm[8].x*w),
                int(lm[8].y*h)
            )


            thumb_px=(
                int(lm[4].x*w),
                int(lm[4].y*h)
            )



            x,y=self._map_to_screen(
                index_px[0],
                index_px[1],
                w,
                h
            )


            x,y=self._smooth(
                x,y
            )


            pyautogui.moveTo(
                x,y
            )



            distance=self._handle_click(
                thumb_px,
                index_px
            )


            if distance<CLICK_DISTANCE_PX:

                gesture="Click"

            else:

                gesture="Move"



            self.mp_draw.draw_landmarks(
                frame,
                cursor_hand,
                self.mp_hands.HAND_CONNECTIONS
            )




        # LEFT HAND SCROLL

        if scroll_hand:


            self._handle_scroll(
                scroll_hand,
                h
            )


            gesture="Scroll"



            self.mp_draw.draw_landmarks(
                frame,
                scroll_hand,
                self.mp_hands.HAND_CONNECTIONS
            )

        else:

            self.prev_scroll_y=None



        return frame,gesture





    # ================= RELEASE =================

    def release(self):

        self.camera.release()

        self.hands.close()





    # ================= TEST RUN =================

    def run(self):

        print("Virtual Mouse Started")

        while True:


            frame,gesture=self.process_frame()



            if frame is not None:


                cv2.putText(
                    frame,
                    gesture,
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2
                )


                cv2.imshow(
                    "AI Virtual Mouse",
                    frame
                )



            if cv2.waitKey(1)&0xFF==ord("q"):

                break



        self.release()

        cv2.destroyAllWindows()





# ================= START =================

if __name__=="__main__":


    controller=HandMouseController()


    try:

        controller.run()


    finally:

        controller.release()