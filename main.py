"""
Gesture Harmony System
Maps hand gestures to musical chords and plays them in real-time using MIDI.

Gestures:
  - Thumbs Up → C Major
  - Peace Sign (V) → G Major
  - Fist → D Major
  - Open Hand → A Major
  - Pinch (thumb+index) → E Major

Controls:
  - 'q' or ESC: Quit
  - 's': Show chord list
  - SPACE: Mute/unmute

INSTALLATION:
  pip install mediapipe opencv-python numpy python-rtmidi
"""

import sys
import cv2

try:
    from gesture_detector import GestureDetector
    from harmony_player import HarmonyPlayer
    from gesture_mappings import list_available_chords, get_chord_for_gesture
except ImportError as e:
    print(f"\n❌ Import Error: {e}")
    print("\nDependencies required. Install with:")
    print("  pip install mediapipe opencv-python numpy python-rtmidi")
    print("\nOr run: python3 check_dependencies.py")
    sys.exit(1)


def display_info(frame, gesture, chord_name, muted):
    """Display gesture and chord information on frame."""
    h, w, _ = frame.shape
    
    # Gesture status
    gesture_text = f"Gesture: {gesture.replace('_', ' ').title()}"
    chord_text = f"Chord: {chord_name}"
    status_text = "MUTED" if muted else "Playing"
    
    cv2.putText(frame, gesture_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, (0, 255, 0), 2)
    cv2.putText(frame, chord_text, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, (255, 0, 0), 2)
    
    color = (0, 0, 255) if muted else (0, 255, 0)
    cv2.putText(frame, status_text, (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, color, 2)
    
    # Instructions
    cv2.putText(frame, "Press 'h' for help, 'q' to quit", (10, h - 20), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)


def display_help():
    """Print help information."""
    print("\n" + "="*50)
    print("GESTURE HARMONY - HELP")
    print("="*50)
    print("\nAvailable Gestures and Chords:")
    chords = list_available_chords()
    gesture_names = ["Thumbs Up", "Peace Sign", "Fist", "Open Hand", "Pinch"]
    for gesture, chord in zip(gesture_names, chords):
        print(f"  {gesture:15} → {chord}")
    print("\nControls:")
    print("  'h' - Show this help")
    print("  'q' or ESC - Quit")
    print("  'SPACE' - Mute/unmute")
    print("  's' - Show chord list")
    print("="*50 + "\n")


def main():
    """Main application loop."""
    print("Initializing Gesture Harmony System...")
    
    # Initialize components
    detector = GestureDetector()
    player = HarmonyPlayer(velocity=100, note_duration=0.5)
    
    # Open webcam
    cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    # Set camera properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    print("Gesture Harmony ready! Press 'h' for help.\n")
    display_help()
    
    muted = False
    prev_gesture = 'none'
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Failed to read frame")
                break
            
            # Flip frame for selfie view
            frame = cv2.flip(frame, 1)
            
            # Detect gesture
            gesture, landmarks, frame = detector.process_frame(frame)
            
            # Play chord if gesture changed and not muted
            if gesture != prev_gesture:
                if not muted:
                    player.play_chord(gesture)
                prev_gesture = gesture
            
            # Display info
            chord_info = get_chord_for_gesture(gesture)
            display_info(frame, gesture, chord_info['name'], muted)
            
            # Show frame
            cv2.imshow('Gesture Harmony', frame)
            
            # Handle key input
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:  # 'q' or ESC
                print("\nExiting...")
                break
            elif key == ord('h'):
                display_help()
            elif key == ord('s'):
                print("\nAvailable Chords:")
                for i, chord in enumerate(list_available_chords(), 1):
                    print(f"  {i}. {chord}")
                print()
            elif key == ord(' '):  # SPACE
                muted = not muted
                if muted:
                    player.stop_chord()
                    print("Muted")
                else:
                    print("Unmuted")
    
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    finally:
        # Clean up
        player.stop_chord()
        player.close()
        detector.close()
        cap.release()
        cv2.destroyAllWindows()
        print("Gesture Harmony closed.")


if __name__ == '__main__':
    main()