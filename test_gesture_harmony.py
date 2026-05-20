"""
Test suite for Gesture Harmony System.
Tests gesture detection, MIDI mapping, and chord playback.
"""

import sys
from gesture_detector import GestureDetector
from harmony_player import HarmonyPlayer
from gesture_mappings import (
    get_chord_for_gesture,
    get_gesture_for_chord,
    list_available_chords,
    list_available_gestures
)


def test_gesture_mappings():
    """Test gesture-to-chord mappings."""
    print("\n" + "="*60)
    print("TEST: Gesture-to-Chord Mappings")
    print("="*60)
    
    gestures = list_available_gestures()
    chords = list_available_chords()
    
    print(f"\nAvailable gestures ({len(gestures)}):")
    for g in gestures:
        print(f"  • {g}")
    
    print(f"\nAvailable chords ({len(chords)}):")
    for c in chords:
        print(f"  • {c}")
    
    print("\nGesture → Chord Mapping:")
    for gesture in gestures:
        chord = get_chord_for_gesture(gesture)
        print(f"  {gesture:15} → {chord['name']:15} (notes: {chord['notes']})")
    
    print("\nReverse Mapping (Chord → Gesture):")
    for chord in chords:
        gesture = get_gesture_for_chord(chord)
        print(f"  {chord:15} → {gesture}")
    
    assert len(gestures) == 5, "Should have 5 gestures"
    assert len(chords) == 5, "Should have 5 chords"
    print("\n✓ Gesture mapping tests passed!")


def test_chord_notes():
    """Test MIDI note assignments for chords."""
    print("\n" + "="*60)
    print("TEST: MIDI Note Assignments")
    print("="*60)
    
    expected = {
        'thumbs_up': [60, 64, 67],  # C Major
        'peace': [67, 71, 74],       # G Major
        'fist': [62, 66, 69],        # D Major
        'open_hand': [69, 73, 76],   # A Major
        'pinch': [64, 68, 71],       # E Major
    }
    
    print("\nChord Note Verification:")
    for gesture, expected_notes in expected.items():
        chord = get_chord_for_gesture(gesture)
        actual_notes = chord['notes']
        match = actual_notes == expected_notes
        status = "✓" if match else "✗"
        print(f"  {status} {gesture:15}: {actual_notes}")
        assert match, f"Mismatch for {gesture}: expected {expected_notes}, got {actual_notes}"
    
    print("\n✓ MIDI note assignment tests passed!")


def test_harmony_player_initialization():
    """Test HarmonyPlayer initialization."""
    print("\n" + "="*60)
    print("TEST: HarmonyPlayer Initialization")
    print("="*60)
    
    player = HarmonyPlayer(velocity=100, note_duration=0.5)
    print("✓ HarmonyPlayer initialized successfully")
    
    assert player.velocity == 100, "Velocity not set correctly"
    print("✓ Velocity setting correct")
    
    assert player.current_notes == [], "Should start with no notes"
    print("✓ No notes playing initially")
    
    assert player.last_gesture is None, "Should start with no gesture"
    print("✓ No gesture history initially")
    
    player.close()
    print("✓ HarmonyPlayer closed successfully")
    print("\n✓ HarmonyPlayer initialization tests passed!")


def test_gesture_detector_initialization():
    """Test GestureDetector initialization."""
    print("\n" + "="*60)
    print("TEST: GestureDetector Initialization")
    print("="*60)
    
    detector = GestureDetector()
    print("✓ GestureDetector initialized successfully")
    
    # Test with None landmarks
    gesture = detector.detect_gesture(None)
    assert gesture == 'none', "Should return 'none' for None landmarks"
    print("✓ Handles None landmarks correctly")
    
    detector.close()
    print("✓ GestureDetector closed successfully")
    print("\n✓ GestureDetector initialization tests passed!")


def test_silence_gesture():
    """Test that 'none' gesture returns silence."""
    print("\n" + "="*60)
    print("TEST: Silence Gesture")
    print("="*60)
    
    chord = get_chord_for_gesture('none')
    assert chord['name'] == 'Silence', "Should return Silence for 'none'"
    assert chord['notes'] == [], "Silence should have no notes"
    print("✓ 'none' gesture correctly maps to Silence")
    print("✓ Silence chord has no notes")
    print("\n✓ Silence gesture tests passed!")


def run_all_tests():
    """Run all test suites."""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*16 + "GESTURE HARMONY TEST SUITE" + " "*16 + "║")
    print("╚" + "="*58 + "╝")
    
    try:
        test_gesture_mappings()
        test_chord_notes()
        test_silence_gesture()
        test_gesture_detector_initialization()
        test_harmony_player_initialization()
        
        print("\n" + "="*60)
        print("✓ ALL TESTS PASSED!")
        print("="*60 + "\n")
        return True
    
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}\n")
        return False
    except Exception as e:
        print(f"\n✗ UNEXPECTED ERROR: {e}\n")
        return False


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
