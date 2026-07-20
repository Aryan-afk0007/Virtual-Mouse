from PyQt5.QtCore import QThread, pyqtSignal
from hand_mouse_controller import HandMouseController


class ControllerThread(QThread):

    def __init__(self):
        super().__init__()
        self.controller = None
        self.running = True

    def run(self):
        self.controller = HandMouseController()

        while self.running:
            self.controller.process_frame()

    def stop(self):
        self.running = False

        if self.controller:
            self.controller.release()