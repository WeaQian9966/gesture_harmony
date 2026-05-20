# Gesture Harmony - Quick Start Guide

## What You've Built

A real-time hand gesture recognition system that maps hand gestures to musical chords and plays them via MIDI!

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install mediapipe opencv-python numpy python-rtmidi
```

### 2. Set Up MIDI (Optional but Recommended)
- **macOS**: Open GarageBand (creates virtual MIDI port) or use loopMIDI
- **Linux**: Install `timidity` or use hardware MIDI device
- **Windows**: Download and run [loopMIDI](https://www.tobias-erichsen.de/software/virtualmidi.html)

### 3. Run the Application
```bash
python3 main.py
```

That's it! You should see a live webcam feed with hand detection.

## How to Use

### Make These Gestures with Your Hand

| Gesture | Position | Chord |
|---------|----------|-------|
| 👍 **Thumbs Up** | Thumb pointing up, fingers curled | **C Major** |
| ✌️ **Peace Sign** | Index & middle fingers spread | **G Major** |
| ✊ **Fist** | All fingers curled | **D Major** |
| ✋ **Open Hand** | All fingers extended | **A Major** |
| 🤏 **Pinch** | Thumb & index tips touching | **E Major** |

### Controls
- Press **'h'** for help menu
- Press **'q'** or **ESC** to quit
- Press **SPACE** to mute/unmute
- Press **'s'** to see chord list

## Project Structure

```
gesture_harmony/
├── main.py                  ← Start here! Main application
├── gesture_detector.py      ← Hand gesture recognition
├── harmony_player.py        ← MIDI chord playback
├── gesture_mappings.py      ← Gesture→Chord mappings
├── README.md                ← Full documentation
├── QUICKSTART.md           ← This file
└── test_gestures.py        ← Unit tests
```

## Key Features

✅ **Real-time Detection** - Recognizes gestures instantly from webcam
✅ **MIDI Output** - Works with any MIDI-compatible software
✅ **5 Major Chords** - C, G, D, A, E major harmonies
✅ **Visual Feedback** - See detected gesture on screen
✅ **Easy Controls** - Simple keyboard shortcuts

## Code Examples

### Play a Single Chord
```python
from harmony_player import HarmonyPlayer

player = HarmonyPlayer(velocity=100)
player.play_chord('thumbs_up')  # Play C Major

import time
time.sleep(2)
player.stop_chord()
player.close()
```

### Detect Hand Gestures
```python
import cv2
from gesture_detector import GestureDetector

detector = GestureDetector()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gesture, landmarks, frame = detector.process_frame(frame)
    print(f"Gesture: {gesture}")
    cv2.imshow('Live', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

detector.close()
cap.release()
```

### Get Chord Information
```python
from gesture_mappings import get_chord_for_gesture

chord = get_chord_for_gesture('peace')
print(chord['name'])      # 'G Major'
print(chord['notes'])     # [67, 71, 74]
print(chord['octave'])    # 4
```

## Troubleshooting

### No Sound?
1. Check if MIDI software/device is running
2. Look for "Connected to MIDI port:" message when starting
3. Try pressing SPACE to unmute
4. Verify system volume is up

### Gesture Not Detected?
1. Make sure lighting is good
2. Keep hand clearly in frame
3. Make distinct, slow gestures
4. Avoid partial hand visibility

### Import Errors?
```bash
pip install mediapipe opencv-python numpy python-rtmidi
```

## What's Included

- **gesture_detector.py** (120 lines) - MediaPipe hand tracking
- **harmony_player.py** (115 lines) - MIDI output control
- **gesture_mappings.py** (75 lines) - Gesture↔Chord mappings
- **main.py** (130 lines) - Complete application
- **Full test suite** - verify.py, test_gestures.py

Total: ~500 lines of clean, documented Python

## Next Steps

1. Run `python3 main.py` and try each gesture
2. Connect to your favorite MIDI software
3. Experiment with velocity/timing settings
4. Check README.md for advanced usage
5. Modify gesture_mappings.py to create custom chords

## Need Help?

Inside the app, press **'h'** to see the help menu!

## Technical Details

- **Framework**: MediaPipe (hand pose estimation)
- **Vision**: OpenCV (video processing)
- **Audio**: python-rtmidi (MIDI output)
- **Language**: Python 3.8+
- **Platform**: macOS, Linux, Windows

---

**Enjoy making music with your gestures! 🎵**
