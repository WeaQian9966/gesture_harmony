"""
Calibration data analyzer - generates recommended thresholds from collected samples.

Usage:
  python3 analyze_calibration.py [--json | --csv | --recommend]

Options:
  --json       Load from gesture_samples/samples.json
  --csv        Load from gesture_samples/samples.csv
  --recommend  Print recommended threshold values for gesture_detector.py
"""

import json
import csv
import sys
from pathlib import Path
from collections import defaultdict
import numpy as np


def load_json_data(filepath='gesture_samples/samples.json'):
    """Load samples from JSON file."""
    if not Path(filepath).exists():
        print(f"Error: {filepath} not found")
        return {}
    
    with open(filepath, 'r') as f:
        return json.load(f)


def load_csv_data(filepath='gesture_samples/samples.csv'):
    """Load samples from CSV file."""
    if not Path(filepath).exists():
        print(f"Error: {filepath} not found")
        return {}
    
    data = defaultdict(list)
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            gesture = row.pop('gesture')
            timestamp = row.pop('timestamp')
            
            # Convert string values to float
            metrics = {}
            for key, value in row.items():
                if value and key:
                    try:
                        metrics[key] = float(value)
                    except ValueError:
                        pass
            
            if metrics:
                data[gesture].append({
                    'timestamp': timestamp,
                    'metrics': metrics
                })
    
    return dict(data)


def print_statistics(data):
    """Print detailed statistics for each gesture."""
    if not data:
        print("No calibration data found")
        return
    
    print("\n" + "="*100)
    print("DETAILED GESTURE STATISTICS")
    print("="*100)
    
    gestures_order = ['thumbs_up', 'peace', 'fist', 'open_hand', 'pinch']
    gesture_names = {
        'thumbs_up': '👍 Thumbs Up',
        'peace': '✌️  Peace',
        'fist': '✊ Fist',
        'open_hand': '✋ Open Hand',
        'pinch': '🤏 Pinch'
    }
    
    key_metrics_per_gesture = {
        'thumbs_up': ['thumb_extension', 'index_extension', 'middle_extension',
                     'ring_extension', 'pinky_extension', 'thumb_above_palm'],
        'peace': ['index_extension', 'middle_extension', 'ring_extension',
                 'pinky_extension', 'index_middle_dist', 'thumb_index_dist'],
        'fist': ['thumb_extension', 'index_extension', 'middle_extension',
                'ring_extension', 'pinky_extension'],
        'open_hand': ['thumb_extension', 'index_extension', 'middle_extension',
                     'ring_extension', 'pinky_extension', 'index_middle_dist', 'hand_width'],
        'pinch': ['thumb_index_dist', 'middle_extension', 'ring_extension',
                 'pinky_extension', 'index_extension']
    }
    
    for gesture in gestures_order:
        if gesture not in data or not data[gesture]:
            continue
        
        samples = data[gesture]
        gesture_display = gesture_names.get(gesture, gesture)
        
        print(f"\n{gesture_display} ({len(samples)} samples)")
        print("-" * 100)
        
        key_metrics = key_metrics_per_gesture.get(gesture, [])
        for metric in key_metrics:
            values = []
            for sample in samples:
                if metric in sample['metrics']:
                    values.append(sample['metrics'][metric])
            
            if values:
                values = np.array(values)
                min_val = np.min(values)
                max_val = np.max(values)
                mean_val = np.mean(values)
                std_val = np.std(values)
                
                print(f"  {metric:25s}  min={min_val:7.4f}  max={max_val:7.4f}  "
                      f"mean={mean_val:7.4f}  std={std_val:7.4f}")
    
    print("\n" + "="*100)


def recommend_thresholds(data):
    """Recommend threshold values based on calibration data."""
    if not data:
        print("No calibration data found")
        return
    
    print("\n" + "="*100)
    print("RECOMMENDED THRESHOLDS FOR gesture_detector.py")
    print("="*100)
    
    gestures_order = ['thumbs_up', 'peace', 'fist', 'open_hand', 'pinch']
    gesture_names = {
        'thumbs_up': '👍 Thumbs Up',
        'peace': '✌️  Peace',
        'fist': '✊ Fist',
        'open_hand': '✋ Open Hand',
        'pinch': '🤏 Pinch'
    }
    
    # Collect metrics for threshold analysis
    thumbs_up_data = data.get('thumbs_up', [])
    peace_data = data.get('peace', [])
    fist_data = data.get('fist', [])
    open_hand_data = data.get('open_hand', [])
    pinch_data = data.get('pinch', [])
    
    print("\n1. BASIC THRESHOLDS")
    print("-" * 100)
    
    # Extended threshold (from thumbs_up and peace)
    extended_values = []
    if thumbs_up_data:
        for sample in thumbs_up_data:
            extended_values.append(sample['metrics'].get('thumb_extension', 0))
    if peace_data:
        for sample in peace_data:
            extended_values.append(sample['metrics'].get('index_extension', 0))
            extended_values.append(sample['metrics'].get('middle_extension', 0))
    
    if extended_values:
        extended_mean = np.mean(extended_values)
        extended_std = np.std(extended_values)
        extended_threshold = extended_mean - extended_std * 0.5
        print(f"  EXTENDED_THRESHOLD = {extended_threshold:.4f}")
        print(f"    (based on thumbs_up & peace mean extension: {extended_mean:.4f})")
    
    # Curled threshold (from fist)
    curled_values = []
    if fist_data:
        for sample in fist_data:
            for key in ['thumb_extension', 'index_extension', 'middle_extension',
                       'ring_extension', 'pinky_extension']:
                if key in sample['metrics']:
                    curled_values.append(sample['metrics'][key])
    
    if curled_values:
        curled_mean = np.mean(curled_values)
        curled_std = np.std(curled_values)
        curled_threshold = curled_mean + curled_std * 0.5
        print(f"  CURLED_THRESHOLD = {curled_threshold:.4f}")
        print(f"    (based on fist mean finger curling: {curled_mean:.4f})")
    
    # Pinch threshold
    pinch_values = []
    if pinch_data:
        for sample in pinch_data:
            if 'thumb_index_dist' in sample['metrics']:
                pinch_values.append(sample['metrics']['thumb_index_dist'])
    
    if pinch_values:
        pinch_mean = np.mean(pinch_values)
        pinch_std = np.std(pinch_values)
        pinch_threshold = pinch_mean + pinch_std * 0.5
        print(f"  PINCH_THRESHOLD = {pinch_threshold:.4f}")
        print(f"    (based on pinch thumb-index distance: {pinch_mean:.4f})")
    
    print("\n2. GESTURE-SPECIFIC RECOMMENDATIONS")
    print("-" * 100)
    
    for gesture in gestures_order:
        if gesture not in data or not data[gesture]:
            continue
        
        samples = data[gesture]
        gesture_display = gesture_names.get(gesture, gesture)
        
        print(f"\n{gesture_display}:")
        
        if gesture == 'thumbs_up':
            thumb_ext = [s['metrics'].get('thumb_extension', 0) for s in samples
                        if 'thumb_extension' in s['metrics']]
            other_ext = []
            for key in ['index_extension', 'middle_extension', 'ring_extension', 'pinky_extension']:
                other_ext.extend([s['metrics'].get(key, 0) for s in samples if key in s['metrics']])
            
            if thumb_ext:
                print(f"  Thumb extended should be > {np.mean(thumb_ext):.4f}")
            if other_ext:
                print(f"  Other fingers should be < {np.mean(other_ext):.4f}")
        
        elif gesture == 'peace':
            index_ext = [s['metrics'].get('index_extension', 0) for s in samples
                        if 'index_extension' in s['metrics']]
            spread = [s['metrics'].get('index_middle_dist', 0) for s in samples
                     if 'index_middle_dist' in s['metrics']]
            
            if index_ext:
                print(f"  Index/Middle should be > {np.mean(index_ext):.4f}")
            if spread:
                print(f"  Finger spread should be > {np.mean(spread):.4f}")
        
        elif gesture == 'fist':
            curled = []
            for key in ['thumb_extension', 'index_extension', 'middle_extension',
                       'ring_extension', 'pinky_extension']:
                curled.extend([s['metrics'].get(key, 0) for s in samples if key in s['metrics']])
            
            if curled:
                print(f"  All fingers should be < {np.mean(curled):.4f}")
        
        elif gesture == 'open_hand':
            extended = []
            for key in ['thumb_extension', 'index_extension', 'middle_extension',
                       'ring_extension', 'pinky_extension']:
                extended.extend([s['metrics'].get(key, 0) for s in samples if key in s['metrics']])
            
            spread = [s['metrics'].get('index_middle_dist', 0) for s in samples
                     if 'index_middle_dist' in s['metrics']]
            
            if extended:
                print(f"  All fingers should be > {np.mean(extended):.4f}")
            if spread:
                print(f"  Finger spread should be > {np.mean(spread):.4f}")
        
        elif gesture == 'pinch':
            pinch = [s['metrics'].get('thumb_index_dist', 0) for s in samples
                    if 'thumb_index_dist' in s['metrics']]
            
            if pinch:
                print(f"  Thumb-Index distance should be < {np.mean(pinch):.4f}")
    
    print("\n3. CODE CHANGES")
    print("-" * 100)
    print("\nAdd these recommended values to gesture_detector.py (lines 84-86):\n")
    
    if extended_values:
        print(f"  EXTENDED_THRESHOLD = {extended_threshold:.4f}")
    if curled_values:
        print(f"  CURLED_THRESHOLD = {curled_threshold:.4f}")
    if pinch_values:
        print(f"  PINCH_THRESHOLD = {pinch_threshold:.4f}")
    
    print("\n" + "="*100)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    option = sys.argv[1]
    
    if option == '--json':
        data = load_json_data()
        print_statistics(data)
    elif option == '--csv':
        data = load_csv_data()
        print_statistics(data)
    elif option == '--recommend':
        data = load_json_data()
        if not data:
            data = load_csv_data()
        recommend_thresholds(data)
    else:
        print(f"Unknown option: {option}")
        print(__doc__)


if __name__ == '__main__':
    main()
