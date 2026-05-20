# Gesture Harmony System

A real-time hand gesture recognition system using MediaPipe that maps predefined hand gestures to musical harmonies and plays them via MIDI.

## Overview

The Gesture Harmony System uses computer vision to detect hand gestures from your webcam and translates them into musical chords that are played in real-time through MIDI output. It's an interactive way to create music with your hands!

## Gestures & Chords

| Gesture | Description | Chord | MIDI Notes |
|---------|-------------|-------|-----------|
| **Thumbs Up** | Thumb pointing up, other fingers curled | C Major | C4, E4, G4 (60, 64, 67) |
| **Peace Sign (V)** | Index and middle extended, spread apart | G Major | G4, B4, D5 (67, 71, 74) |
| **Fist** | All fingers curled | D Major | D4, F#4, A4 (62, 66, 69) |
| **Open Hand** | All fingers extended | A Major | A4, C#5, E5 (69, 73, 76) |
| **Pinch** | Thumb and index tips close together | E Major | E4, G#4, B4 (64, 68, 71) |

## System Architecture

```
┌─────────────────────────────────────────┐
│         Gesture Harmony System          │
├─────────────────────────────────────────┤
│                                         │
│  Webcam Input (Video Stream)            │
│         ↓                               │
│  ┌─────────────────────────────┐        │
│  │  GestureDetector            │        │
│  │  (MediaPipe Hands)          │        │
│  │  → Detect Hand Landmarks    │        │
│  │  → Classify Gesture         │        │
│  └─────────────────────────────┘        │
│         ↓                               │
│  Gesture (e.g., "thumbs_up")            │
│         ↓                               │
│  ┌─────────────────────────────┐        │
│  │  Gesture Mappings           │        │
│  │  → Map to Chord             │        │
│  │  → Map to MIDI Notes        │        │
│  └─────────────────────────────┘        │
│         ↓                               │
│  Chord Info (notes: [60, 64, 67])       │
│         ↓                               │
│  ┌─────────────────────────────┐        │
│  │  HarmonyPlayer              │        │
│  │  (MIDI Output)              │        │
│  │  → Send Note On             │        │
│  │  → Hold Notes               │        │
│  │  → Send Note Off            │        │
│  └─────────────────────────────┘        │
│         ↓                               │
│  MIDI Output → Sound Device             │
│  (Audio Hardware or Virtual MIDI)       │
│                                         │
└─────────────────────────────────────────┘
```

## Modules

### `gesture_detector.py`
**Hand gesture recognition using MediaPipe**

**Key Classes:**
- `GestureDetector`: Main detector class
  - `detect_gesture(landmarks)`: Classify hand gesture from MediaPipe landmarks
  - `process_frame(frame)`: Process video frame and return gesture
  - `close()`: Clean up resources

**How It Works:**
1. Uses MediaPipe Hands to track 21 hand landmarks in real-time
2. Analyzes finger extension/curling and positions
3. Calculates distances between key points (fingertips, joints)
4. Matches patterns to predefined gesture templates
5. Returns gesture name ('thumbs_up', 'peace', 'fist', etc.)

### `harmony_player.py`
**MIDI-based chord playback**

**Key Classes:**
- `HarmonyPlayer`: MIDI output controller
  - `play_chord(gesture)`: Play chord for a gesture
  - `stop_chord()`: Stop all playing notes
  - `note_on(note, velocity)`: Send MIDI Note On
  - `note_off(note)`: Send MIDI Note Off
  - `all_notes_off()`: Emergency stop
  - `set_velocity(velocity)`: Change volume (0-127)

**Features:**
- Automatic MIDI port detection and connection
- Falls back to virtual MIDI port if no hardware available
- Simultaneous note playback for chord harmony
- Smooth gesture transitions

### `gesture_mappings.py`
**Gesture-to-chord mapping definitions**

**Key Functions:**
- `get_chord_for_gesture(gesture)`: Returns chord info and MIDI notes
- `get_gesture_for_chord(chord_name)`: Reverse lookup
- `list_available_chords()`: All available chords
- `list_available_gestures()`: All gesture names

### `main.py`
**Main application with real-time webcam interface**

**Features:**
- Live video feed with hand skeleton overlay
- Real-time gesture detection and display
- Automatic chord playback on gesture recognition
- Interactive keyboard controls
- Help menu and chord listing
- Mute/unmute functionality

## Installation

### Requirements
- Python 3.8+
- Webcam
- MIDI output device (hardware or virtual software)

### Dependencies
```bash
pip install mediapipe
pip install opencv-python
pip install numpy
pip install python-rtmidi
```

Or install from requirements:
```bash
pip install -r requirements.txt  # if updated
```

### MIDI Setup

#### macOS
- GarageBand, Logic Pro, or other DAW will create virtual MIDI ports
- Or use [loopMIDI](https://www.tobias-erichsen.de/software/virtualmidi.html)

#### Linux
- Install `timidity` for software synthesizer: `sudo apt-get install timidity`
- Or use hardware MIDI device

#### Windows
- Use [loopMIDI](https://www.tobias-erichsen.de/software/virtualmidi.html) for virtual MIDI
- Or connect hardware MIDI device

## Usage

### Run the Application
```bash
python3 main.py
```

### Keyboard Controls
| Key | Action |
|-----|--------|
| `h` | Show help menu |
| `q` / `ESC` | Quit application |
| `SPACE` | Mute/unmute |
| `s` | Show available chords |

### Interactive Session Example
```
$ python3 main.py

Initializing Gesture Harmony System...
Connected to MIDI port: IAC Bus 1
Gesture Harmony ready! Press 'h' for help.

==================================================
GESTURE HARMONY - HELP
==================================================

Available Gestures and Chords:
  Thumbs Up       → C Major
  Peace Sign      → G Major
  Fist            → D Major
  Open Hand       → A Major
  Pinch           → E Major

Controls:
  'h' - Show this help
  'q' or ESC - Quit
  'SPACE' - Mute/unmute
  's' - Show chord list
==================================================
```

## Code Examples

### Example 1: Detect a Gesture from Webcam
```python
import cv2
from gesture_detector import GestureDetector

detector = GestureDetector()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gesture, landmarks, frame = detector.process_frame(frame)
    
    print(f"Detected gesture: {gesture}")
    
    cv2.imshow('Gesture', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

detector.close()
cap.release()
cv2.destroyAllWindows()
```

### Example 2: Play Chord from Gesture
```python
from harmony_player import HarmonyPlayer
from gesture_mappings import get_chord_for_gesture

player = HarmonyPlayer(velocity=100)

# Play C Major (thumbs up gesture)
player.play_chord('thumbs_up')

# Show what's playing
chord = get_chord_for_gesture('thumbs_up')
print(f"Playing: {chord['name']}")
print(f"MIDI Notes: {chord['notes']}")

import time
time.sleep(2)

player.stop_chord()
player.close()
```

### Example 3: Play Chord Sequence
```python
from harmony_player import HarmonyPlayer

player = HarmonyPlayer(velocity=100, note_duration=1.0)

# Play a progression: C → G → D → A → E
progression = ['thumbs_up', 'peace', 'fist', 'open_hand', 'pinch']
player.play_chord_sequence(progression, delay=1.5)

player.close()
```

## MIDI Note Reference

### All Major Chords Used
- **C Major**: C4 (60), E4 (64), G4 (67)
- **D Major**: D4 (62), F#4 (66), A4 (69)
- **E Major**: E4 (64), G#4 (68), B4 (71)
- **G Major**: G4 (67), B4 (71), D5 (74)
- **A Major**: A4 (69), C#5 (73), E5 (76)

### MIDI Note Numbers
```
Middle C (C4) = 60
C#4 = 61
D4 = 62
D#4 = 63
E4 = 64
...
B5 = 83 (highest note in this system)
```

## Troubleshooting

### No Sound When Running
1. Check MIDI port connection: Look for "Connected to MIDI port:" message
2. Ensure your MIDI device/software is running
3. Check system volume
4. Try mute key (SPACE) to toggle mute
5. Verify velocity is not 0: `player.set_velocity(100)`

### Gesture Not Detecting
1. Ensure webcam is clear and well-lit
2. Make clear, distinct gestures (avoid partial gestures)
3. Keep hand within camera frame
4. Check that hand landmarks are being tracked (should see hand skeleton)
5. Try adjusting hand position or angle

### MediaPipe Not Found
```bash
pip install mediapipe
```

### OpenCV Not Found
```bash
pip install opencv-python
```

### python-rtmidi Not Found
```bash
pip install python-rtmidi
```

## Performance

- **Frame Rate**: ~30 FPS (depends on hardware and gesture complexity)
- **Latency**: ~100-200ms from gesture to sound (network and MIDI dependent)
- **Hand Detection Confidence**: 50% minimum (configurable)

## Future Enhancements

- [ ] Additional gesture vocabulary (OK sign, pointing, etc.)
- [ ] Gesture velocity → volume mapping
- [ ] Gesture speed → note duration
- [ ] Hand position → octave selection
- [ ] Gesture sequences → musical patterns
- [ ] Chord progression recording and playback
- [ ] Visual note feedback (on-screen keyboard)
- [ ] OSC output alternative to MIDI
- [ ] Finger individual note control (5 fingers = 5 notes)
- [ ] Gesture confidence threshold adjustment

## Testing

Run the unit tests to verify the system:
```bash
python3 test_gestures.py
```

Expected output: All tests pass with green checkmarks (✓)

## License

This project is provided as-is for educational and creative use.

## Author

Created with MediaPipe, OpenCV, and python-rtmidi.
