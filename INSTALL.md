# Installation & Troubleshooting Guide

## Quick Fix for "AttributeError: module 'mediapipe' has no attribute 'solutions'"

This error means **MediaPipe is not properly installed**.

### Solution

```bash
pip install mediapipe
```

Or install all dependencies at once:

```bash
pip install mediapipe opencv-python numpy python-rtmidi
```

---

## Complete Installation Steps

### 1. Check Dependencies

First, check what's installed:

```bash
python3 check_dependencies.py
```

This will show you which packages are missing and exactly what to install.

### 2. Install Required Packages

**All-in-one installation:**

```bash
pip install mediapipe opencv-python numpy python-rtmidi
```

**Or install individually:**

```bash
pip install mediapipe           # Hand gesture detection
pip install opencv-python       # Video processing  
pip install numpy               # Numerical computing
pip install python-rtmidi       # MIDI output
```

### 3. Verify Installation

```bash
python3 verify.py
```

Should show: "OK All modules working!"

### 4. Test the System

```bash
python3 test_gestures.py
```

Should show: "✓ ALL UNIT TESTS PASSED!"

### 5. Run the Application

```bash
python3 main.py
```

---

## Platform-Specific Setup

### macOS

1. Install dependencies:

   ```bash
   pip install mediapipe opencv-python numpy python-rtmidi
   ```

2. Set up MIDI output:
   - Open **GarageBand** (creates virtual MIDI port automatically)
   - Or download [loopMIDI](https://www.tobias-erichsen.de/software/virtualmidi.html)

3. Run:

   ```bash
   python3 main.py
   ```

### Linux (Ubuntu/Debian)

1. Install system dependencies:

   ```bash
   sudo apt-get update
   sudo apt-get install python3-pip python3-dev libportaudio2
   ```

2. Install Python packages:

   ```bash
   pip install mediapipe opencv-python numpy python-rtmidi
   ```

3. Set up MIDI output:

   ```bash
   sudo apt-get install timidity
   timidity -iA &  # Start timidity in background
   ```

4. Run:

   ```bash
   python3 main.py
   ```

### Windows

1. Install dependencies:

   ```bash
   pip install mediapipe opencv-python numpy python-rtmidi
   ```

2. Set up MIDI output:
   - Download [loopMIDI](https://www.tobias-erichsen.de/software/virtualmidi.html)
   - Run loopMIDI.exe
   - Click "+" to create a virtual MIDI port

3. Run:

   ```bash
   python3 main.py
   ```

---

## Common Issues & Fixes

### Issue 1: "ModuleNotFoundError: No module named 'mediapipe'"

**Cause:** MediaPipe not installed

**Fix:**

```bash
pip install mediapipe
```

### Issue 2: "AttributeError: module 'mediapipe' has no attribute 'solutions'"

**Cause:** MediaPipe installed incorrectly or wrong version

**Fix:**

```bash
pip uninstall mediapipe
pip install mediapipe
```

If that doesn't work, try:

```bash
pip install --upgrade mediapipe
```

### Issue 3: "ModuleNotFoundError: No module named 'cv2'"

**Cause:** OpenCV not installed

**Fix:**

```bash
pip install opencv-python
```

### Issue 4: "ModuleNotFoundError: No module named 'rtmidi'"

**Cause:** python-rtmidi not installed

**Fix:**

```bash
pip install python-rtmidi
```

### Issue 5: No sound when running

**Cause:** MIDI output not configured

**Fix:**

- macOS: Open GarageBand first
- Linux: Run `timidity -iA &` in terminal
- Windows: Open loopMIDI first

### Issue 6: Gesture not detected

**Cause:** Poor lighting or unclear gesture

**Fix:**

- Ensure good lighting in the room
- Make gestures slowly and clearly
- Keep hand fully in the camera frame
- Try adjusting hand position/angle

### Issue 7: "Error: Could not open webcam"

**Cause:** Webcam not accessible

**Fix:**

- Check webcam is connected and working
- Grant camera permission in system settings
- Close other apps using the webcam
- Try: `python3 -c "import cv2; cap = cv2.VideoCapture(0); print(cap.isOpened())"`

---

## Dependency Checker

Use the automated dependency checker to diagnose issues:

```bash
python3 check_dependencies.py
```

Output example:

```
GESTURE HARMONY - DEPENDENCY CHECKER
====================================

Checking dependencies...

  ✓ MediaPipe            OK
  ✓ OpenCV               OK
  ✓ NumPy                OK
  ✗ python-rtmidi        MISSING
```

---

## Virtual Environment Setup (Recommended)

To avoid system Python conflicts, use a virtual environment:

```bash
# Create virtual environment
python3 -m venv gesture_harmony_env

# Activate it
# macOS/Linux:
source gesture_harmony_env/bin/activate
# Windows:
gesture_harmony_env\Scripts\activate

# Install dependencies
pip install mediapipe opencv-python numpy python-rtmidi

# Run the application
python3 main.py
```

---

## Pip Installation Issues

If pip install hangs or fails, try:

```bash
# Upgrade pip
pip install --upgrade pip

# Clear pip cache
pip cache purge

# Try installing again
pip install mediapipe opencv-python numpy python-rtmidi
```

---

## Testing Each Component

### Test 1: Can you run Python?

```bash
python3 --version
```

### Test 2: Do you have pip?

```bash
pip --version
```

### Test 3: Can you import each module?

```bash
python3 -c "import mediapipe; print('MediaPipe: OK')"
python3 -c "import cv2; print('OpenCV: OK')"
python3 -c "import numpy; print('NumPy: OK')"
python3 -c "import rtmidi; print('python-rtmidi: OK')"
```

### Test 4: Check all gesture mappings

```bash
python3 test_gestures.py
```

### Test 5: Quick verification

```bash
python3 verify.py
```

---

## Still Having Issues?

1. Run: `python3 check_dependencies.py` - shows what's missing
2. Check: README.md → Troubleshooting section
3. Verify: `python3 test_gestures.py` - tests all mappings
4. See: QUICKSTART.md → Common Issues

---

## MIDI Setup Verification

To verify MIDI is working:

```python
from harmony_player import HarmonyPlayer

player = HarmonyPlayer(velocity=100)
print("MIDI initialized")
print(f"Current notes: {player.current_notes}")
player.close()
```

Should print:

```
MIDI initialized
Current notes: []
```

---

## Performance Troubleshooting

If the application runs slowly:

- Close other applications
- Improve lighting for better gesture detection
- Reduce camera resolution (edit main.py)
- Check CPU usage: `top` (macOS/Linux) or Task Manager (Windows)

---

## Need Help?

- **Installation questions?** → See QUICKSTART.md
- **How to use?** → See README.md  
- **Architecture/code?** → See PROJECT_SUMMARY.txt
- **Quick fix?** → Run `python3 check_dependencies.py`

Everything should work now! 🎵
