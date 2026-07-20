# 🖱️ AI Virtual Mouse Pro

An Virtual Mouse that lets you control your computer using hand gestures. Built with **Python**, **OpenCV**, **MediaPipe**, **PyAutoGUI**, and **PyQt5**, the project provides smooth cursor movement, click and scroll gestures, and a modern desktop dashboard.

---

## ✨ Features

- 🖱️ Cursor control using your index finger
- 👆 Pinch gesture for left-click
- 📜 Scroll using your left hand
- 🎥 Real-time hand tracking with MediaPipe
- ⚡ Smooth and responsive cursor movement
- 🖥️ Modern PyQt5 Dashboard
- 📷 Live camera preview
- 📊 Real-time gesture detection
- 🎯 Easy-to-use interface
- 🔧 Customizable settings

---

## 🛠️ Tech Stack

- Python 3.10+
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy
- PyQt5

---

## 📁 Project Structure

```text
VirtualGameController/
│
├── main.py                    # Application entry point
├── ui.py                      # PyQt5 dashboard
├── hand_mouse_controller.py   # Hand tracking & mouse control
├── controller_thread.py       # Background processing
├── requirements.txt           # Required packages
├── README.md                  # Project documentation
└── dark.qss                   # Optional stylesheet
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Aryan-afk0007/VirtualGameController.git
```

### 2. Open the project

```bash
cd VirtualGameController
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

Start the application using:

```bash
python main.py
```

> **Note:** `main.py` launches the complete PyQt5 dashboard and initializes the hand-tracking controller.

---

## ✋ Hand Gestures

| Gesture | Action |
|---------|--------|
| Right Hand Index Finger | Move Cursor |
| Right Hand Thumb + Index Pinch | Left Click |
| Left Hand Move Up | Scroll Up |
| Left Hand Move Down | Scroll Down |

---

## 📸 Dashboard Features

- Live Camera Feed
- Camera Status
- Hand Detection Status
- Current Gesture
- FPS Counter
- Click Counter
- Scroll Counter
- Cursor Speed Control
- Smoothness Control
- Start / Pause / Stop Buttons

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 💡 Tips

- Use the project in a well-lit environment.
- Keep your hands inside the camera frame.
- Make sure your webcam is connected.
- Avoid fast hand movements for better accuracy.

---

## 🚀 Future Improvements

- Right Click Gesture
- Drag & Drop Gesture
- Volume Control
- Brightness Control
- Screenshot Gesture
- Voice Commands
- Multi-Monitor Support
- Custom Gesture Training

---

## 👨‍💻 Author

**Aryan Mane**

🎓 Diploma in Computer Engineering

GitHub: https://github.com/Aryan-afk0007

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub. It helps others discover the project and motivates future improvements.
