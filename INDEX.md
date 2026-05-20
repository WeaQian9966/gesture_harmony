# Gesture Harmony System - File Index

## Quick Navigation

### Get Started (Read First)
- **QUICKSTART.md** - 5-minute setup guide (start here!)
- **README.md** - Complete documentation
- **PROJECT_SUMMARY.txt** - Project overview

### Core Application
- **main.py** - Main application with live webcam interface
  - Run with: `python3 main.py`

### Core Modules (Implementation)
- **gesture_detector.py** - Hand gesture recognition using MediaPipe
  - Detects 5 hand gestures: thumbs up, peace, fist, open hand, pinch
  
- **harmony_player.py** - MIDI chord playback
  - Plays chords via MIDI output
  - Supports hardware and virtual ports
  
- **gesture_mappings.py** - Gesture-to-chord mappings
  - Maps gestures to musical chords
  - Defines MIDI note assignments

### Testing & Verification
- **test_gestures.py** - Unit tests (all tests passing ✓)
  - Run with: `python3 test_gestures.py`
  
- **test_gesture_harmony.py** - Comprehensive test suite
  - More detailed testing with MediaPipe
  
- **verify.py** - Quick verification script
  - Run with: `python3 verify.py`

## How to Use

### First Time Setup
1. Read **QUICKSTART.md**
2. Install dependencies: `pip install mediapipe opencv-python numpy python-rtmidi`
3. Run tests: `python3 test_gestures.py`

### Run the Application
```bash
python3 main.py
```

### Make Hand Gestures
- **Thumbs Up** → C Major chord
- **Peace Sign** → G Major chord
- **Fist** → D Major chord
- **Open Hand** → A Major chord
- **Pinch** → E Major chord

## File Organization

```
gesture_harmony/
├── Documentation/
│   ├── QUICKSTART.md          ← Start here (5 min)
│   ├── README.md              ← Full reference
│   └── PROJECT_SUMMARY.txt    ← Overview
│
├── Application/
│   └── main.py                ← Run this
│
├── Core Modules/
│   ├── gesture_detector.py    ← Hand recognition
│   ├── harmony_player.py      ← MIDI playback
│   └── gesture_mappings.py    ← Chord definitions
│
└── Testing/
    ├── test_gestures.py       ← Run tests
    ├── test_gesture_harmony.py
    ├── verify.py
    └── global_requirements.txt
```

## Keyboard Controls

| Key | Action |
|-----|--------|
| `h` | Help menu |
| `q` / `ESC` | Quit |
| `SPACE` | Mute/unmute |
| `s` | Show chords |

## Gesture-to-Chord Mapping

| Gesture | Chord | MIDI Notes |
|---------|-------|-----------|
| Thumbs Up | C Major | 60, 64, 67 |
| Peace Sign | G Major | 67, 71, 74 |
| Fist | D Major | 62, 66, 69 |
| Open Hand | A Major | 69, 73, 76 |
| Pinch | E Major | 64, 68, 71 |

## Getting Help

1. **Quick setup**: Read **QUICKSTART.md**
2. **Full reference**: Check **README.md**
3. **Troubleshooting**: See README.md → Troubleshooting section
4. **In-app help**: Press 'h' while running main.py

## Requirements

- Python 3.8+
- mediapipe
- opencv-python
- numpy
- python-rtmidi

## Next Steps

1. Open **QUICKSTART.md**
2. Follow setup instructions
3. Run: `python3 main.py`
4. Make hand gestures to play music!

---

**Everything is ready to use! Start with QUICKSTART.md →**
