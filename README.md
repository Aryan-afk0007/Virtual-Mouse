# Virtual Mouse Controller (Hand Gesture, OpenCV + Mediapipe)

Control your mouse cursor, clicks, and page scrolling using just your
hands and a webcam — no extra hardware required.

- **Right hand** → moves the cursor. Pinch thumb + index finger to click.
- **Left hand** → move up/down to scroll the page.

Built with low latency in mind: threaded camera capture (always
processes the newest frame, never a stale queued one), zero artificial
delay on mouse calls, and light smoothing tuned to kill jitter without
adding a noticeable lag between your hand and the cursor.

## Demo

Run the script, show your webcam your right hand, and move your index
finger around the screen. Pinch to click. Show your left hand and move
it up or down to scroll.

## Requirements

- Python 3.8+
- A webcam
- Windows, macOS, or Linux

## Installation

```bash
git clone <your-repo-url>
cd <your-repo-folder>
pip install -r requirements.txt
```

## Usage

```bash
python hand_mouse_controller.py
```

- Press **q** in the preview window to quit.
- A preview window shows the camera feed, hand landmarks, and current FPS.

## Configuration

All tunable settings live at the top of `hand_mouse_controller.py`:

| Setting | Description |
|---|---|
| `CAM_INDEX` | Which webcam to use (0 = default) |
| `CAM_WIDTH`, `CAM_HEIGHT` | Camera resolution — lower is faster |
| `FRAME_REDUCTION` | Margin inside the camera view that maps to the full screen |
| `SMOOTHENING` | Cursor smoothing — higher is smoother but slightly more lag |
| `CLICK_DISTANCE_PX` | Thumb–index pixel distance that triggers a click |
| `CLICK_COOLDOWN` | Minimum seconds between clicks |
| `CURSOR_HAND` / `SCROLL_HAND` | Which hand controls the cursor vs. scrolling |
| `SCROLL_SENSITIVITY` | How much a hand movement scrolls |
| `SCROLL_DEADZONE_PX` | Ignore tiny movement below this to prevent drift |
| `SCROLL_MAX_STEP` | Clamp on scroll amount per frame |
| `SCROLL_INVERT` | Flip scroll direction if it feels backwards |
| `SHOW_PREVIEW` | Set `False` to disable the camera preview window |

> **Note:** Mediapipe's left/right hand labelling can occasionally come
> out mirrored depending on your camera setup. If cursor and scroll
> hands feel swapped, just swap the `CURSOR_HAND` / `SCROLL_HAND` values.

## How it avoids lag

- Camera capture runs in its own thread and always serves the most
  recent frame only — old frames are dropped rather than queued.
- `pyautogui.PAUSE` is set to `0` (the default `0.1s` delay after every
  mouse call is the most common cause of visible cursor lag).
- Mediapipe runs at `model_complexity=0`, the fastest hand-tracking model.
- Scrolling uses raw per-frame movement deltas rather than smoothed
  values, so it responds immediately.

