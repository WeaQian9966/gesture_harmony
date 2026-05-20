#!/usr/bin/env python3
"""
Gesture Harmony - Dependency Check & Installation Assistant

Checks for required dependencies and provides installation instructions.
"""

import sys
import subprocess


def check_module(name, import_name=None):
    """Check if a module is installed."""
    if import_name is None:
        import_name = name
    
    try:
        __import__(import_name)
        return True, None
    except ImportError as e:
        return False, str(e)


def main():
    print("\n" + "="*70)
    print("GESTURE HARMONY - DEPENDENCY CHECKER")
    print("="*70)
    
    dependencies = [
        ("MediaPipe", "mediapipe"),
        ("OpenCV", "cv2"),
        ("NumPy", "numpy"),
        ("python-rtmidi", "rtmidi"),
    ]
    
    print("\nChecking dependencies...\n")
    
    all_good = True
    missing = []
    
    for display_name, import_name in dependencies:
        installed, error = check_module(display_name, import_name)
        status = "✓" if installed else "✗"
        print(f"  {status} {display_name:20} ", end="")
        
        if installed:
            print("OK")
        else:
            print("MISSING")
            missing.append((display_name, import_name))
            all_good = False
    
    if all_good:
        print("\n" + "="*70)
        print("✓ ALL DEPENDENCIES INSTALLED!")
        print("="*70)
        print("\nYou can now run: python3 main.py\n")
        return 0
    
    print("\n" + "="*70)
    print("MISSING DEPENDENCIES")
    print("="*70)
    
    print("\nInstall all at once:")
    print("  pip install mediapipe opencv-python numpy python-rtmidi")
    
    print("\nOr install individually:")
    for display_name, import_name in missing:
        if import_name == "cv2":
            print(f"  pip install opencv-python  # {display_name}")
        elif import_name == "rtmidi":
            print(f"  pip install python-rtmidi  # {display_name}")
        else:
            print(f"  pip install {import_name}  # {display_name}")
    
    print("\n" + "="*70)
    print("AFTER INSTALLATION")
    print("="*70)
    print("\n1. Set up MIDI output:")
    print("   - macOS: Open GarageBand (creates virtual MIDI port)")
    print("   - Linux: Install timidity (sudo apt-get install timidity)")
    print("   - Windows: Download loopMIDI")
    print("             https://www.tobias-erichsen.de/software/virtualmidi.html")
    
    print("\n2. Run: python3 main.py")
    print("\n3. Make hand gestures to create music!\n")
    
    return 1


if __name__ == '__main__':
    sys.exit(main())
