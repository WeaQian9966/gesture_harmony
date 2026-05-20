"""
Gesture calibration and data collection tool.
Records distance metrics for each gesture to determine practical thresholds.

Usage:
  python3 calibrate_gestures.py

Controls:
  1-5: Select gesture (1=thumbs_up, 2=peace, 3=fist, 4=open_hand, 5=pinch)
  SPACE: Record sample for selected gesture
  'a': Show analysis/statistics
  's': Show statistics in terminal
  'c': Clear all data
  'q': Quit
"""

import cv2
import numpy as np
import json
import csv
from pathlib import Path
from datetime import datetime
from collections import defaultdict
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import mediapipe as mp

# Gestures and their descriptions
GESTURES = {
    '1': 'thumbs_up',
    '2': 'peace',
    '3': 'fist',
    '4': 'open_hand',
    '5': 'pinch'
}

GESTURE_DISPLAY = {
    'thumbs_up': '👍 Thumbs Up',
    'peace': '✌️  Peace',
    'fist': '✊ Fist',
    'open_hand': '✋ Open Hand',
    'pinch': '🤏 Pinch'
}

GESTURE_HINTS = {
    'thumbs_up': 'Thumb extended up, other fingers curled',
    'peace': 'Index and middle extended in V-shape, others curled',
    'fist': 'All fingers tightly curled',
    'open_hand': 'All fingers extended and spread apart',
    'pinch': 'Thumb and index close together, others curled'
}


class GestureCalibrator:
    """Collects gesture samples for threshold calibration."""
    
    def __init__(self, output_dir='gesture_samples'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize MediaPipe
        self._init_hand_landmarker()
        
        # Initialize video capture
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        # Data storage
        self.samples = defaultdict(list)
        self.current_gesture = None
        self.frame_idx = 0
        
        # Load existing data if available
        self._load_data()
        
    def _init_hand_landmarker(self):
        """Initialize MediaPipe Hand Landmarker."""
        BaseOptions = python.BaseOptions
        HandLandmarker = vision.HandLandmarker
        HandLandmarkerOptions = vision.HandLandmarkerOptions
        RunningMode = vision.RunningMode
        
        try:
            options = HandLandmarkerOptions(
                base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
                running_mode=RunningMode.VIDEO,
                num_hands=1,
                min_hand_detection_confidence=0.5,
                min_hand_presence_confidence=0.5,
                min_tracking_confidence=0.5
            )
            self.hand_landmarker = HandLandmarker.create_from_options(options)
        except Exception:
            options = HandLandmarkerOptions(
                base_options=BaseOptions(),
                running_mode=RunningMode.VIDEO,
                num_hands=1,
                min_hand_detection_confidence=0.5,
                min_hand_presence_confidence=0.5,
                min_tracking_confidence=0.5
            )
            self.hand_landmarker = HandLandmarker.create_from_options(options)
    
    def _load_data(self):
        """Load existing samples data."""
        data_file = self.output_dir / 'samples.json'
        if data_file.exists():
            try:
                with open(data_file, 'r') as f:
                    data = json.load(f)
                    self.samples = defaultdict(list, data)
                    print(f"✓ Loaded {sum(len(v) for v in self.samples.values())} existing samples")
            except Exception as e:
                print(f"Error loading data: {e}")
    
    def _save_data(self):
        """Save samples to JSON file."""
        data_file = self.output_dir / 'samples.json'
        with open(data_file, 'w') as f:
            json.dump(dict(self.samples), f, indent=2)
    
    def _save_csv(self):
        """Save samples to CSV file."""
        csv_file = self.output_dir / 'samples.csv'
        
        if not self.samples:
            return
        
        # Collect all metric keys
        all_metrics = set()
        for samples in self.samples.values():
            for sample in samples:
                all_metrics.update(sample['metrics'].keys())
        
        all_metrics = sorted(list(all_metrics))
        
        with open(csv_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['gesture', 'timestamp'] + all_metrics)
            
            for gesture, samples in self.samples.items():
                for sample in samples:
                    row = [gesture, sample['timestamp']]
                    for metric in all_metrics:
                        row.append(sample['metrics'].get(metric, ''))
                    writer.writerow(row)
        
        print(f"✓ Saved to {csv_file}")
    
    def _extract_metrics(self, landmarks):
        """Extract all distance metrics from landmarks."""
        if landmarks is None or len(landmarks) < 21:
            return None
        
        def get_coords(lm):
            if hasattr(lm, 'x'):
                return (lm.x, lm.y, lm.z)
            return tuple(lm)
        
        # Key landmarks
        thumb_tip = get_coords(landmarks[4])
        index_tip = get_coords(landmarks[8])
        middle_tip = get_coords(landmarks[12])
        ring_tip = get_coords(landmarks[16])
        pinky_tip = get_coords(landmarks[20])
        
        thumb_ip = get_coords(landmarks[3])
        index_pip = get_coords(landmarks[6])
        middle_pip = get_coords(landmarks[10])
        ring_pip = get_coords(landmarks[14])
        pinky_pip = get_coords(landmarks[18])
        
        palm_center = get_coords(landmarks[0])
        thumb_mcp = get_coords(landmarks[2])
        
        def distance(p1, p2):
            return np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)
        
        # Calculate all metrics
        metrics = {
            # Finger extensions (tip to PIP joint)
            'thumb_extension': distance(thumb_tip, thumb_ip),
            'index_extension': distance(index_tip, index_pip),
            'middle_extension': distance(middle_tip, middle_pip),
            'ring_extension': distance(ring_tip, ring_pip),
            'pinky_extension': distance(pinky_tip, pinky_pip),
            
            # Finger-to-palm distances
            'thumb_to_palm': distance(thumb_tip, palm_center),
            'index_to_palm': distance(index_tip, palm_center),
            'middle_to_palm': distance(middle_tip, palm_center),
            'ring_to_palm': distance(ring_tip, palm_center),
            'pinky_to_palm': distance(pinky_tip, palm_center),
            
            # Finger-to-finger distances
            'thumb_index_dist': distance(thumb_tip, index_tip),
            'index_middle_dist': distance(index_tip, middle_tip),
            'middle_ring_dist': distance(middle_tip, ring_tip),
            'ring_pinky_dist': distance(ring_tip, pinky_tip),
            
            # Hand geometry
            'thumb_above_palm': palm_center[1] - thumb_tip[1],
            'hand_width': distance(index_tip, pinky_tip),
            'hand_height': distance(thumb_mcp, pinky_pip),
        }
        
        return metrics
    
    def _draw_info(self, frame, landmarks, metrics):
        """Draw landmark points and metrics on frame."""
        h, w = frame.shape[:2]
        
        # Draw landmarks
        if landmarks:
            for i, lm in enumerate(landmarks):
                if hasattr(lm, 'x'):
                    x, y = int(lm.x * w), int(lm.y * h)
                else:
                    x, y = int(lm[0] * w), int(lm[1] * h)
                
                cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)
        
        # Draw metrics on screen
        if metrics:
            y_offset = 30
            cv2.putText(frame, "=== Metrics ===", (10, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
            y_offset += 20
            
            # Show key metrics for current gesture
            key_metrics = self._get_key_metrics(self.current_gesture)
            for metric in key_metrics:
                if metric in metrics:
                    value = metrics[metric]
                    cv2.putText(frame, f"{metric}: {value:.3f}",
                               (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.35,
                               (0, 255, 255), 1)
                    y_offset += 18
    
    def _get_key_metrics(self, gesture):
        """Get key metrics to display for a gesture."""
        if gesture == 'thumbs_up':
            return ['thumb_extension', 'index_extension', 'middle_extension',
                   'ring_extension', 'pinky_extension', 'thumb_above_palm']
        elif gesture == 'peace':
            return ['index_extension', 'middle_extension', 'ring_extension',
                   'pinky_extension', 'index_middle_dist', 'thumb_index_dist']
        elif gesture == 'fist':
            return ['thumb_extension', 'index_extension', 'middle_extension',
                   'ring_extension', 'pinky_extension']
        elif gesture == 'open_hand':
            return ['thumb_extension', 'index_extension', 'middle_extension',
                   'ring_extension', 'pinky_extension', 'index_middle_dist', 'hand_width']
        elif gesture == 'pinch':
            return ['thumb_index_dist', 'middle_extension', 'ring_extension',
                   'pinky_extension', 'index_extension']
        return []
    
    def _draw_ui(self, frame):
        """Draw UI elements."""
        h, w = frame.shape[:2]
        
        # Instructions
        cv2.putText(frame, "GESTURE CALIBRATION", (w - 300, 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # Status
        if self.current_gesture:
            gesture_display = GESTURE_DISPLAY.get(self.current_gesture, self.current_gesture)
            hint = GESTURE_HINTS.get(self.current_gesture, '')
            
            cv2.putText(frame, f"Selected: {gesture_display}", (10, h - 120),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            cv2.putText(frame, f"Hint: {hint}", (10, h - 100),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.35, (200, 200, 0), 1)
            
            sample_count = len(self.samples.get(self.current_gesture, []))
            cv2.putText(frame, f"Samples: {sample_count}", (10, h - 80),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Select gesture: 1-5 (or 'q' to quit)", (10, h - 80),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 100, 0), 1)
        
        # Controls
        controls_text = [
            "CONTROLS:",
            "1-5: Select gesture",
            "SPACE: Record sample",
            "a: Show analysis",
            "s: Terminal stats",
            "c: Clear data",
            "q: Quit"
        ]
        
        y = 50
        for text in controls_text:
            cv2.putText(frame, text, (w - 200, y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.35, (200, 200, 200), 1)
            y += 20
    
    def _show_analysis(self):
        """Show statistics analysis in a new window."""
        if not self.samples:
            print("No samples recorded yet")
            return
        
        # Create analysis image
        analysis_img = np.zeros((1200, 800, 3), dtype=np.uint8)
        analysis_img[:] = (30, 30, 30)
        
        y_offset = 40
        line_height = 30
        
        cv2.putText(analysis_img, "GESTURE STATISTICS", (20, y_offset),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        y_offset += 50
        
        for gesture in sorted(self.samples.keys()):
            if not self.samples[gesture]:
                continue
            
            gesture_display = GESTURE_DISPLAY.get(gesture, gesture)
            sample_count = len(self.samples[gesture])
            
            cv2.putText(analysis_img, f"{gesture_display} ({sample_count} samples)",
                       (20, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                       (0, 255, 0), 1)
            y_offset += line_height
            
            # Calculate statistics
            key_metrics = self._get_key_metrics(gesture)
            for metric in key_metrics:
                values = []
                for sample in self.samples[gesture]:
                    if metric in sample['metrics']:
                        values.append(sample['metrics'][metric])
                
                if values:
                    min_val = min(values)
                    max_val = max(values)
                    mean_val = np.mean(values)
                    std_val = np.std(values)
                    
                    text = f"  {metric}: min={min_val:.3f} max={max_val:.3f} mean={mean_val:.3f} std={std_val:.3f}"
                    cv2.putText(analysis_img, text, (40, y_offset),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.35, (200, 200, 100), 1)
                    y_offset += 20
            
            y_offset += 10
        
        cv2.imshow("Analysis", analysis_img)
    
    def _print_statistics(self):
        """Print statistics to terminal."""
        if not self.samples:
            print("No samples recorded yet")
            return
        
        print("\n" + "="*80)
        print("GESTURE STATISTICS")
        print("="*80)
        
        for gesture in sorted(self.samples.keys()):
            if not self.samples[gesture]:
                continue
            
            gesture_display = GESTURE_DISPLAY.get(gesture, gesture)
            sample_count = len(self.samples[gesture])
            
            print(f"\n{gesture_display} ({sample_count} samples)")
            print("-" * 80)
            
            key_metrics = self._get_key_metrics(gesture)
            for metric in key_metrics:
                values = []
                for sample in self.samples[gesture]:
                    if metric in sample['metrics']:
                        values.append(sample['metrics'][metric])
                
                if values:
                    min_val = min(values)
                    max_val = max(values)
                    mean_val = np.mean(values)
                    std_val = np.std(values)
                    
                    print(f"  {metric:25s}: "
                          f"min={min_val:7.4f}  max={max_val:7.4f}  "
                          f"mean={mean_val:7.4f}  std={std_val:7.4f}")
        
        print("\n" + "="*80)
    
    def record_sample(self, landmarks, metrics):
        """Record a sample for the current gesture."""
        if not self.current_gesture or not metrics:
            return False
        
        sample = {
            'timestamp': datetime.now().isoformat(),
            'metrics': metrics,
            'frame_idx': self.frame_idx
        }
        
        self.samples[self.current_gesture].append(sample)
        self._save_data()
        self._save_csv()
        
        return True
    
    def run(self):
        """Main calibration loop."""
        print("\n" + "="*80)
        print("GESTURE CALIBRATION TOOL")
        print("="*80)
        print("Select a gesture (1-5) and record samples by pressing SPACE")
        print("Press 's' to see statistics, 'q' to quit")
        print("="*80 + "\n")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)
            h, w = frame.shape[:2]
            
            # Process frame with MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
            
            detection_result = self.hand_landmarker.detect_for_video(
                mp_image, self.frame_idx
            )
            self.frame_idx += 1
            
            landmarks = None
            metrics = None
            if detection_result.hand_landmarks and len(detection_result.hand_landmarks) > 0:
                landmarks = detection_result.hand_landmarks[0]
                metrics = self._extract_metrics(landmarks)
            
            # Draw info
            if landmarks and metrics:
                self._draw_info(frame, landmarks, metrics)
            
            # Draw UI
            self._draw_ui(frame)
            
            cv2.imshow("Gesture Calibrator", frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                break
            elif chr(key) in GESTURES:
                self.current_gesture = GESTURES[chr(key)]
                print(f"\n✓ Selected: {GESTURE_DISPLAY[self.current_gesture]}")
                print(f"  Hint: {GESTURE_HINTS[self.current_gesture]}")
                print(f"  Current samples: {len(self.samples.get(self.current_gesture, []))}")
            elif key == ord(' '):  # Space
                if landmarks and metrics and self.current_gesture:
                    self.record_sample(landmarks, metrics)
                    print(f"✓ Sample recorded! Total: {len(self.samples[self.current_gesture])}")
            elif key == ord('a'):  # Analysis
                self._show_analysis()
            elif key == ord('s'):  # Statistics
                self._print_statistics()
            elif key == ord('c'):  # Clear
                response = input("Clear all data? (y/n): ")
                if response.lower() == 'y':
                    self.samples = defaultdict(list)
                    self._save_data()
                    print("✓ Data cleared")
        
        self.cap.release()
        cv2.destroyAllWindows()
        
        print("\n" + "="*80)
        print("FINAL STATISTICS")
        print("="*80)
        self._print_statistics()
        print(f"\nData saved to: {self.output_dir}")
        print(f"  samples.json: Complete sample data")
        print(f"  samples.csv:  Data in CSV format for Excel/analysis")


if __name__ == '__main__':
    calibrator = GestureCalibrator()
    calibrator.run()
