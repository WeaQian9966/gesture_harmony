#!/usr/bin/env python3
"""Quick verification that all modules are working."""

from gesture_mappings import get_chord_for_gesture, list_available_gestures, list_available_chords
from harmony_player import HarmonyPlayer

print("\n" + "="*60)
print("GESTURE HARMONY - QUICK VERIFICATION")
print("="*60)

print("\nModule Imports: OK")
print("Gestures available: {}".format(len(list_available_gestures())))
print("Chords available: {}".format(len(list_available_chords())))

print("\nChord Mappings:")
for gesture in list_available_gestures():
    chord = get_chord_for_gesture(gesture)
    print("  {} -> {}".format(gesture, chord['name']))

print("\n" + "="*60)
print("OK All modules working!")
print("="*60)
print("\nTo start: python3 main.py\n")
