# Gesture Calibration Tool

A practical tool to collect real-world hand gesture data and determine optimal threshold values for gesture detection.

## Why Calibration Matters

The initial threshold values in `gesture_detector.py` are estimates based on MediaPipe documentation:

- `EXTENDED_THRESHOLD = 0.07` (finger extended)
- `CURLED_THRESHOLD = 0.035` (finger curled)
- `PINCH_THRESHOLD = 0.04` (thumb-index distance)

These work well on average but may need tuning for:

- Your hand size (larger/smaller hands have different distances)
- Your camera distance and angle
- Your lighting conditions
- Your gesture consistency

## Quick Start

```bash
python3 calibrate_gestures.py
```

## How It Works

1. **Select a gesture** (press 1-5)
2. **Perform the gesture** in front of the camera
3. **Record samples** (press SPACE) - collect 10-20 samples per gesture
4. **View statistics** (press 's') to see min/max/mean/std for each metric
5. **Analyze patterns** to find the right thresholds
6. **Update** `gesture_detector.py` with your calibrated values

## Controls

| Key | Action |
|-----|--------|
| `1` | Select Thumbs Up gesture |
| `2` | Select Peace gesture |
| `3` | Select Fist gesture |
| `4` | Select Open Hand gesture |
| `5` | Select Pinch gesture |
| `SPACE` | Record a sample for the selected gesture |
| `s` | Print statistics to terminal |
| `a` | Show analysis in pop-up window |
| `c` | Clear all data (requires confirmation) |
| `q` | Quit |

## Gesture Descriptions

### 👍 Thumbs Up (1)

- **Thumb**: Extended upward
- **Others**: Curled downward
- **Hint**: Make a thumbs-up gesture

### ✌️ Peace (2)

- **Index & Middle**: Extended in V-shape
- **Ring & Pinky**: Curled downward
- **Thumb**: Curled
- **Hint**: Victory/peace sign with 2 fingers

### ✊ Fist (3)

- **All fingers**: Completely curled
- **Hint**: Make a tight fist

### ✋ Open Hand (4)

- **All fingers**: Extended and spread
- **Hint**: Open palm facing camera, fingers separated

### 🤏 Pinch (5)

- **Thumb & Index**: Very close together (pinching)
- **Middle**: Extended
- **Ring & Pinky**: Curled
- **Hint**: Make a pinching gesture

## Metrics Collected

For each gesture sample, the tool records 17 distance metrics:

### Finger Extensions (tip to PIP joint)

- `thumb_extension`: Thumb tip to thumb IP joint
- `index_extension`: Index tip to index PIP joint
- `middle_extension`: Middle tip to middle PIP joint
- `ring_extension`: Ring tip to ring PIP joint
- `pinky_extension`: Pinky tip to pinky PIP joint

### Finger-to-Palm Distances

- `thumb_to_palm`: Thumb tip distance from palm center
- `index_to_palm`: Index tip distance from palm center
- `middle_to_palm`: Middle tip distance from palm center
- `ring_to_palm`: Ring tip distance from palm center
- `pinky_to_palm`: Pinky tip distance from palm center

### Finger-to-Finger Distances

- `thumb_index_dist`: Distance between thumb and index tips
- `index_middle_dist`: Distance between index and middle tips
- `middle_ring_dist`: Distance between middle and ring tips
- `ring_pinky_dist`: Distance between ring and pinky tips

### Hand Geometry

- `thumb_above_palm`: How far thumb extends above palm (Y-axis)
- `hand_width`: Distance from index to pinky tip
- `hand_height`: Height of hand (thumb MCP to pinky PIP)

## Output Files

Calibration data is saved to `gesture_samples/`:

### `samples.json`

Complete sample data in JSON format:

```json
{
  "thumbs_up": [
    {
      "timestamp": "2025-05-20T09:35:06.830000",
      "metrics": {
        "thumb_extension": 0.089,
        "index_extension": 0.042,
        ...
      },
      "frame_idx": 150
    },
    ...
  ]
}
```

### `samples.csv`

Data in CSV format for easy import to Excel or analysis tools:

```csv
gesture,timestamp,thumb_extension,index_extension,middle_extension,...
thumbs_up,2025-05-20T09:35:06.830000,0.089,0.042,...
peace,2025-05-20T09:35:12.540000,0.065,0.095,...
```

## Workflow: Collecting Samples

### For Each Gesture

1. **Press 1-5** to select gesture
2. **Perform 15-30 variations**:
   - Different hand angles
   - Different distances from camera
   - Different hand sizes/positions
   - Example: For thumbs up, record at different arm heights and angles
3. **Press SPACE** to record each sample
4. **Watch the metrics** on screen update in real-time

### Tips for Better Samples

- ✅ Keep lighting consistent
- ✅ Ensure hand is clearly visible (not too close/far)
- ✅ Perform natural, realistic variations
- ✅ Record similar number of samples per gesture (10-30)
- ✅ Include edge cases (different camera angles)

## Workflow: Analyzing Data

### View Statistics

```bash
python3 calibrate_gestures.py
# ... collect samples ...
# Press 's' to see terminal output
```

Example output:

```
================================================================================
GESTURE STATISTICS
================================================================================

👍 Thumbs Up (20 samples)
────────────────────────────────────────────────────────────────────────────
  thumb_extension:     min=0.0800  max=0.1200  mean=0.0950  std=0.0120
  index_extension:     min=0.0200  max=0.0400  mean=0.0300  std=0.0070
  middle_extension:    min=0.0100  max=0.0350  mean=0.0220  std=0.0090
  ring_extension:      min=0.0150  max=0.0380  mean=0.0270  std=0.0080
  pinky_extension:     min=0.0120  max=0.0400  mean=0.0280  std=0.0090
  thumb_above_palm:    min=0.0800  max=0.1500  mean=0.1100  std=0.0200

✌️  Peace (18 samples)
────────────────────────────────────────────────────────────────────────────
  index_extension:     min=0.0750  max=0.1200  mean=0.0950  std=0.0130
  middle_extension:    min=0.0780  max=0.1150  mean=0.0920  std=0.0120
  ring_extension:      min=0.0150  max=0.0350  mean=0.0240  std=0.0060
  pinky_extension:     min=0.0180  max=0.0380  mean=0.0280  std=0.0070
  index_middle_dist:   min=0.0500  max=0.0850  mean=0.0680  std=0.0100
  thumb_index_dist:    min=0.0350  max=0.0650  mean=0.0480  std=0.0090
```

## Interpreting Statistics

### Mean (average)

- **Use this** as your recommended threshold
- Example: If index_extension mean=0.095 for "peace", use 0.095 as threshold

### Min/Max (range)

- Shows natural variation in your hand movements
- **Add safety margin**: Use mean - 1*std as lower threshold
- **Add safety margin**: Use mean + 1*std as upper threshold

### Std Dev (standard deviation)

- Measures consistency of your gestures
- Low std dev (< 0.015): Your gesture is consistent
- High std dev (> 0.03): Your gesture varies a lot

## Example: Calibrating Thresholds

### Scenario: Peace sign not recognized

1. **Collect 20 peace samples** (press 2, then SPACE 20 times)
2. **Check statistics** (press s):

   ```
   index_middle_dist: min=0.0480  max=0.0820  mean=0.0650  std=0.0110
   ```

3. **Current threshold** in code: `SPREAD = 0.04-0.05`
4. **Problem**: Current threshold (0.05) might reject samples where dist=0.048
5. **Solution**: Lower threshold to `0.045` to catch all your peace signs
6. **Update** gesture_detector.py line XX: `SPREAD = 0.045`

### Scenario: Open hand falsely detected as open hand (correct but too eager)

1. **Collect other gesture samples** (peace, fist, etc.)
2. **Check statistics**:

   ```
   Peace - index_middle_dist: mean=0.0650
   Open hand - index_middle_dist: mean=0.0720
   ```

3. **Current code**: Requires `index_middle_dist > 0.04` for open hand
4. **Problem**: Peace signs with dist=0.065 might match
5. **Solution**: Require spread > 0.065 for open hand (use mean of "open hand" samples)
6. **Update** gesture_detector.py: `min_spread = 0.065`

## Updating Thresholds

Once you've identified optimal thresholds from your data:

1. **Open** `gesture_detector.py`
2. **Find** lines 84-86:

   ```python
   EXTENDED_THRESHOLD = 0.07
   CURLED_THRESHOLD = 0.035
   PINCH_THRESHOLD = 0.04
   ```

3. **Update** with your calibrated values (use mean values from statistics)
4. **Test** with `python3 main.py` to verify improvements
5. **Iterate** if needed

## Advanced: Gesture-Specific Thresholds

For more precision, you can add gesture-specific thresholds in `gesture_detector.py`:

```python
# Before (current):
d_index = distance(index_tip, index_pip)
if d_index > 0.07:  # same threshold for all gestures
    # extended

# After (advanced):
THRESHOLDS = {
    'thumbs_up': {'extended': 0.075, 'curled': 0.030},
    'peace': {'extended': 0.090, 'curled': 0.025},
    'fist': {'extended': 0.050, 'curled': 0.020},
    'open_hand': {'extended': 0.095, 'curled': 0.035},
    'pinch': {'extended': 0.070, 'curled': 0.030}
}

# Use thresholds[current_gesture]['extended'] in detect_gesture()
```

## Troubleshooting

### No hand detected

- Ensure hand is visible in frame
- Try moving hand closer/farther from camera
- Check lighting conditions

### Metrics show wild values (very high std dev)

- Your gesture performance is inconsistent
- Try to perform gestures more consistently
- Record additional samples with better technique

### All statistics show very similar values across gestures

- Gestures may be too similar
- Try to exaggerate the differences
- Ensure you're performing the right gesture (check hint)

### Can't find right threshold that separates two gestures

- Collect more samples from both gestures
- Look for a metric that shows clear separation
- Consider adjusting gesture definitions

## Next Steps

1. **Run calibration**: `python3 calibrate_gestures.py`
2. **Collect 20-30 samples** for each gesture
3. **Review statistics** (press 's')
4. **Update thresholds** in `gesture_detector.py`
5. **Test live**: `python3 main.py`
6. **Iterate** until accuracy is acceptable

## Files Generated

After running calibration:

```
gesture_samples/
├── samples.json          # Complete metric data
└── samples.csv           # Excel-compatible format
```

You can:

- Open `samples.csv` in Excel to analyze visually
- Use `samples.json` for programmatic analysis
- Back up both files before re-running calibration
- Compare different calibration runs by renaming folders
