"""
Gesture to musical harmony mappings.
Maps hand gestures to MIDI notes for major chords.
"""

# MIDI note numbers for major chords
GESTURE_TO_CHORD = {
    'thumbs_up': {
        'name': 'C Major',
        'notes': [60, 64, 67],  # C4, E4, G4
        'octave': 4
    },
    'peace': {
        'name': 'G Major',
        'notes': [67, 71, 74],  # G4, B4, D5
        'octave': 4
    },
    'fist': {
        'name': 'D Major',
        'notes': [62, 66, 69],  # D4, F#4, A4
        'octave': 4
    },
    'open_hand': {
        'name': 'A Major',
        'notes': [69, 73, 76],  # A4, C#5, E5
        'octave': 4
    },
    'pinch': {
        'name': 'E Major',
        'notes': [64, 68, 71],  # E4, G#4, B4
        'octave': 4
    },
    'none': {
        'name': 'Silence',
        'notes': [],
        'octave': None
    }
}

# Reverse mapping for display
CHORD_TO_GESTURE = {v['name']: k for k, v in GESTURE_TO_CHORD.items()}


def get_chord_for_gesture(gesture):
    """
    Get MIDI notes for a gesture.
    
    Args:
        gesture: Gesture name string
        
    Returns:
        dict: Chord information with 'name', 'notes', and 'octave'
    """
    return GESTURE_TO_CHORD.get(gesture, GESTURE_TO_CHORD['none'])


def get_gesture_for_chord(chord_name):
    """
    Get gesture name for a chord.
    
    Args:
        chord_name: Chord name string
        
    Returns:
        str: Gesture name
    """
    return CHORD_TO_GESTURE.get(chord_name, 'none')


def list_available_chords():
    """
    List all available chords.
    
    Returns:
        list: Chord names (excluding 'Silence')
    """
    return [v['name'] for k, v in GESTURE_TO_CHORD.items() if k != 'none']


def list_available_gestures():
    """
    List all available gestures.
    
    Returns:
        list: Gesture names (excluding 'none')
    """
    return [k for k in GESTURE_TO_CHORD.keys() if k != 'none']
