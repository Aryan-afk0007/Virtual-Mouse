"""
AI Virtual Mouse Pro Dashboard
PyQt5 UI + HandMouseController
"""

import time
import cv2

from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSlider,
)

from PyQt5.QtCore import Qt, QTimer

from PyQt5.QtGui import (
    QFont,
    QImage,
    QPixmap
)



class MainWindow(QMainWindow):


    def __init__(self, mouse_controller):

        super().__init__()


        self.mouse_controller = mouse_controller


        self.running = False


        self.last_time = time.time()



        self.setWindowTitle(
            "AI Virtual Mouse Pro"
        )

        self.resize(
            1400,
            800
        )



        # ================= CENTRAL =================

        central = QWidget()

        self.setCentralWidget(
            central
        )


        main_layout = QHBoxLayout()

        central.setLayout(
            main_layout
        )



        # ================= LEFT PANEL =================


        left = QFrame()

        left.setFixedWidth(230)


        left_layout = QVBoxLayout(left)



        title = QLabel(
            "🤖 AI Virtual Mouse"
        )

        title.setFont(
            QFont(
                "Segoe UI",
                14,
                QFont.Bold
            )
        )

        title.setStyleSheet(
            "color:white;"
        )

        title.setAlignment(
            Qt.AlignCenter
        )



        self.start_btn = QPushButton(
            "▶ Start"
        )

        self.pause_btn = QPushButton(
            "⏸ Pause"
        )

        self.stop_btn = QPushButton(
            "⏹ Stop"
        )



        for btn in [
            self.start_btn,
            self.pause_btn,
            self.stop_btn
        ]:

            btn.setMinimumHeight(45)

            btn.setStyleSheet("""
            QPushButton{
                background:#3B82F6;
                color:white;
                border-radius:10px;
                font-size:14px;
            }

            QPushButton:hover{
                background:#2563EB;
            }
            """)



        left_layout.addWidget(title)

        left_layout.addSpacing(20)

        left_layout.addWidget(
            self.start_btn
        )

        left_layout.addWidget(
            self.pause_btn
        )

        left_layout.addWidget(
            self.stop_btn
        )

        left_layout.addStretch()



        # ================= CAMERA PANEL =================


        center = QFrame()


        center_layout = QVBoxLayout(center)



        self.camera = QLabel(
            "Camera Preview"
        )


        self.camera.setAlignment(
            Qt.AlignCenter
        )


        self.camera.setStyleSheet("""
        QLabel{
            background:black;
            color:white;
            border:2px dashed gray;
            border-radius:10px;
            font-size:22px;
        }
        """)


        self.camera.setMinimumHeight(
            650
        )


        center_layout.addWidget(
            self.camera
        )




        # ================= RIGHT PANEL =================


        right = QFrame()

        right.setFixedWidth(260)


        right_layout = QVBoxLayout(right)



        heading = QLabel(
            "Status"
        )


        heading.setFont(
            QFont(
                "Segoe UI",
                16,
                QFont.Bold
            )
        )


        heading.setStyleSheet(
            "color:white;"
        )



        self.camera_status = QLabel(
            "📷 Camera : OFF"
        )

        self.hand_status = QLabel(
            "✋ Hand : Not Detected"
        )

        self.gesture = QLabel(
            "🤚 Gesture : None"
        )

        self.fps = QLabel(
            "⚡ FPS : 0"
        )

        self.clicks = QLabel(
            "🖱 Clicks : 0"
        )

        self.scrolls = QLabel(
            "📜 Scrolls : 0"
        )



        labels=[
            self.camera_status,
            self.hand_status,
            self.gesture,
            self.fps,
            self.clicks,
            self.scrolls
        ]



        right_layout.addWidget(
            heading
        )



        for lbl in labels:

            lbl.setStyleSheet(
                "color:white;font-size:14px;"
            )

            right_layout.addWidget(
                lbl
            )



        speed = QLabel(
            "Cursor Speed"
        )

        speed.setStyleSheet(
            "color:white;"
        )


        self.speed_slider = QSlider(
            Qt.Horizontal
        )


        self.speed_slider.setRange(
            1,10
        )


        self.speed_slider.setValue(
            5
        )



        smooth = QLabel(
            "Smoothness"
        )


        smooth.setStyleSheet(
            "color:white;"
        )


        self.smooth_slider = QSlider(
            Qt.Horizontal
        )


        self.smooth_slider.setRange(
            1,10
        )


        self.smooth_slider.setValue(
            5
        )



        right_layout.addWidget(speed)

        right_layout.addWidget(
            self.speed_slider
        )


        right_layout.addWidget(smooth)

        right_layout.addWidget(
            self.smooth_slider
        )


        right_layout.addStretch()




        # ================= ADD PANELS =================


        main_layout.addWidget(left)

        main_layout.addWidget(
            center,
            1
        )

        main_layout.addWidget(right)



        self.setStyleSheet("""
        QMainWindow{
            background:#111827;
        }
        """)



        # ================= TIMER =================


        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_frame
        )

        self.timer.start(
            30
        )



        # BUTTON EVENTS

        self.start_btn.clicked.connect(
            self.start_mouse
        )


        self.pause_btn.clicked.connect(
            self.pause_mouse
        )


        self.stop_btn.clicked.connect(
            self.stop_mouse
        )




    # ================= UPDATE CAMERA =================


    def update_frame(self):


        if not self.running:

            return



        frame, gesture = self.mouse_controller.process_frame()



        if frame is None:

            return



        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        h,w,ch = rgb.shape


        bytes_per_line = ch*w



        image = QImage(
            rgb.data,
            w,
            h,
            bytes_per_line,
            QImage.Format_RGB888
        )



        self.camera.setPixmap(
            QPixmap.fromImage(image)
        )



        self.gesture.setText(
            f"🤚 Gesture : {gesture}"
        )



        fps = 1 / max(
            time.time()-self.last_time,
            0.001
        )


        self.last_time=time.time()


        self.fps.setText(
            f"⚡ FPS : {int(fps)}"
        )



        self.camera_status.setText(
            "📷 Camera : ON"
        )



    # ================= BUTTONS =================


    def start_mouse(self):

        self.running=True



    def pause_mouse(self):

        self.running=False



    def stop_mouse(self):

        self.running=False



    # ================= CLOSE =================


    def closeEvent(self,event):

        self.mouse_controller.release()

        event.accept()