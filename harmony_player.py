"""
MIDI harmony player module.
Handles real-time MIDI output for chord playback.
"""

import time
from gesture_mappings import get_chord_for_gesture

try:
    import rtmidi
    HAS_RTMIDI = True
except ImportError:
    HAS_RTMIDI = False


class HarmonyPlayer:
    """Plays musical harmonies using MIDI output."""
    
    def __init__(self, velocity=80, note_duration=0.5):
        """
        Initialize MIDI output.
        
        Args:
            velocity: MIDI velocity (0-127), controls volume
            note_duration: Duration to hold notes (seconds)
        """
        self.velocity = velocity
        self.note_duration = note_duration
        self.current_notes = []
        self.last_gesture = None
        
        if not HAS_RTMIDI:
            print("Warning: python-rtmidi not installed. MIDI playback will be simulated.")
            print("Install with: pip install python-rtmidi")
            self.midiout = None
            return
        
        try:
            self.midiout = rtmidi.MidiOut()
            available_ports = self.midiout.get_ports()
            
            if available_ports:
                self.midiout.open_port(0)
                print(f"Connected to MIDI port: {available_ports[0]}")
            else:
                # Create virtual port if no port available
                self.midiout.open_virtual_port("Gesture Harmony Output")
                print("Created virtual MIDI port: Gesture Harmony Output")
        except Exception as e:
            print(f"Warning: Could not initialize MIDI output: {e}")
            print("MIDI playback will be simulated.")
            self.midiout = None
    
    def note_on(self, note, velocity=None):
        """
        Send MIDI Note On message.
        
        Args:
            note: MIDI note number (0-127)
            velocity: Note velocity (0-127)
        """
        if velocity is None:
            velocity = self.velocity
        
        if self.midiout:
            msg = [0x90, note, velocity]  # Note On, channel 1
            self.midiout.send_message(msg)
    
    def note_off(self, note):
        """
        Send MIDI Note Off message.
        
        Args:
            note: MIDI note number (0-127)
        """
        if self.midiout:
            msg = [0x80, note, 0]  # Note Off, channel 1
            self.midiout.send_message(msg)
    
    def all_notes_off(self):
        """Send All Notes Off to stop all playing notes."""
        if self.midiout:
            msg = [0xB0, 0x7B, 0]  # All Notes Off
            self.midiout.send_message(msg)
    
    def play_chord(self, gesture):
        """
        Play a chord based on gesture.
        Stops previous chord and starts new one.
        
        Args:
            gesture: Gesture name string
        """
        # Stop previous notes if different gesture
        if gesture != self.last_gesture:
            self.stop_chord()
        
        chord_info = get_chord_for_gesture(gesture)
        notes = chord_info['notes']
        
        if not notes:
            return
        
        # Play all notes in chord simultaneously
        for note in notes:
            self.note_on(note)
        
        self.current_notes = notes
        self.last_gesture = gesture
    
    def stop_chord(self):
        """Stop playing current chord."""
        for note in self.current_notes:
            self.note_off(note)
        
        self.current_notes = []
        self.last_gesture = None
    
    def play_chord_sequence(self, chords, delay=1.0):
        """
        Play a sequence of chords (blocking).
        
        Args:
            chords: List of gesture names
            delay: Time between chords (seconds)
        """
        for gesture in chords:
            self.play_chord(gesture)
            time.sleep(delay)
            self.stop_chord()
    
    def set_velocity(self, velocity):
        """
        Set MIDI velocity (volume).
        
        Args:
            velocity: Velocity value (0-127)
        """
        self.velocity = max(0, min(127, velocity))
    
    def close(self):
        """Clean up MIDI resources."""
        if self.midiout:
            self.all_notes_off()
            self.midiout.close_port()
