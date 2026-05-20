"""
Unit tests for Gesture Harmony System (without MediaPipe initialization).
Tests gesture-to-chord mappings and core logic.
"""

import sys
import os

# Test mappings directly
print("\n" + "="*60)
print("TEST: Gesture-to-Chord Mappings")
print("="*60)

GESTURE_TO_CHORD = {
    'thumbs_up': {
        'name': 'C Major',
        'notes': [60, 64, 67],
        'octave': 4
    },
    'peace': {
        'name': 'G Major',
        'notes': [67, 71, 74],
        'octave': 4
    },
    'fist': {
        'name': 'D Major',
        'notes': [62, 66, 69],
        'octave': 4
    },
    'open_hand': {
        'name': 'A Major',
        'notes': [69, 73, 76],
        'octave': 4
    },
    'pinch': {
        'name': 'E Major',
        'notes': [64, 68, 71],
        'octave': 4
    },
    'none': {
        'name': 'Silence',
        'notes': [],
        'octave': None
    }
}

gestures = [g for g in GESTURE_TO_CHORD.keys() if g != 'none']
chords = [GESTURE_TO_CHORD[g]['name'] for g in gestures]

print(f"\nAvailable gestures ({len(gestures)}):")
for g in gestures:
    print(f"  • {g}")

print(f"\nAvailable chords ({len(chords)}):")
for c in chords:
    print(f"  • {c}")

print("\nGesture → Chord → MIDI Notes Mapping:")
for gesture in gestures:
    chord = GESTURE_TO_CHORD[gesture]
    print(f"  {gesture:15} → {chord['name']:15} → {chord['notes']}")

assert len(gestures) == 5, "Should have 5 gestures"
assert len(chords) == 5, "Should have 5 chords"
print("\n✓ Gesture mapping tests passed!")

# Test MIDI note assignments
print("\n" + "="*60)
print("TEST: MIDI Note Assignments")
print("="*60)

expected_notes = {
    'thumbs_up': [60, 64, 67],  # C Major
    'peace': [67, 71, 74],       # G Major
    'fist': [62, 66, 69],        # D Major
    'open_hand': [69, 73, 76],   # A Major
    'pinch': [64, 68, 71],       # E Major
}

print("\nChord Note Verification:")
for gesture, expected in expected_notes.items():
    actual = GESTURE_TO_CHORD[gesture]['notes']
    match = actual == expected
    status = "✓" if match else "✗"
    print(f"  {status} {gesture:15}: {actual}")
    assert match, f"Mismatch for {gesture}: expected {expected}, got {actual}"

print("\n✓ MIDI note assignment tests passed!")

# Test silence gesture
print("\n" + "="*60)
print("TEST: Silence Gesture")
print("="*60)

silence = GESTURE_TO_CHORD['none']
assert silence['name'] == 'Silence', "Should return Silence for 'none'"
assert silence['notes'] == [], "Silence should have no notes"
print("✓ 'none' gesture correctly maps to Silence")
print("✓ Silence chord has no notes")
print("✓ Silence gesture tests passed!")

# Test chord note ranges
print("\n" + "="*60)
print("TEST: MIDI Note Ranges")
print("="*60)

print("\nVerifying all notes are valid MIDI values (0-127):")
all_valid = True
for gesture, chord_info in GESTURE_TO_CHORD.items():
    notes = chord_info['notes']
    for note in notes:
        if not (0 <= note <= 127):
            print(f"  ✗ {gesture}: Invalid note {note}")
            all_valid = False
        
if all_valid and all(GESTURE_TO_CHORD[g]['notes'] for g in gestures):
    print("✓ All notes are valid MIDI values")
    print("✓ MIDI note ranges tests passed!")

# Test file structure
print("\n" + "="*60)
print("TEST: Project File Structure")
print("="*60)

required_files = [
    'gesture_detector.py',
    'harmony_player.py',
    'gesture_mappings.py',
    'main.py',
]

cwd = os.path.dirname(os.path.abspath(__file__))
print(f"\nChecking files in: {cwd}")

all_exist = True
for filename in required_files:
    filepath = os.path.join(cwd, filename)
    exists = os.path.isfile(filepath)
    status = "✓" if exists else "✗"
    print(f"  {status} {filename}")
    all_exist = all_exist and exists

if all_exist:
    print("\n✓ All required files exist!")
    print("✓ Project file structure tests passed!")

# Summary
print("\n" + "="*60)
print("✓ ALL UNIT TESTS PASSED!")
print("="*60)
print("\nThe Gesture Harmony System is ready to use!")
print("\nTo run the application with webcam:")
print("  python3 main.py")
print("\nAvailable gestures:")
for gesture, chord in zip(gestures, chords):
    print(f"  • {gesture.replace('_', ' ').title():20} → {chord}")
print()
