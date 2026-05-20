# Gesture Calibration Tool - Complete Index

## 📁 Files Created

| File | Size | Purpose |
|------|------|---------|
| **calibrate_gestures.py** | 18 KB | Main tool: collect samples from your hand gestures |
| **analyze_calibration.py** | 11 KB | Analysis tool: generate recommended thresholds |
| **CALIBRATION.md** | 10 KB | Comprehensive guide with detailed explanations |
| **CALIBRATION_QUICKSTART.txt** | 4 KB | Quick start guide (read this first!) |
| **CALIBRATION_SUMMARY.txt** | 5 KB | Quick reference with workflow overview |

## 🎯 The Problem

Currently: Almost all gestures detected as "open hand" ✗

Why: Generic thresholds (0.07 extended, 0.035 curled) don't match YOUR hand, camera, and lighting.

Solution: Collect YOUR data → Calculate YOUR statistics → Use YOUR thresholds ✓

## ⚡ Quick Start (5 Steps)

```bash
# 1. Start collection tool
python3 calibrate_gestures.py

# 2. Collect samples (press 1-5 to select, SPACE to record 20x each)
# - Thumbs Up, Peace, Fist, Open Hand, Pinch

# 3. View statistics (press 's' during run)
# Output: mean values = your recommended thresholds

# 4. Analyze recommendations
python3 analyze_calibration.py --recommend

# 5. Update and test
# - Edit gesture_detector.py lines 84-86
# - Update EXTENDED_THRESHOLD, CURLED_THRESHOLD, PINCH_THRESHOLD
# - Run: python3 main.py
```

## 📚 Reading Guide

### Start Here (2 minutes)

- **CALIBRATION_QUICKSTART.txt** - 3-step overview, controls, example

### Then (10 minutes)

- **CALIBRATION.md** - Detailed explanations, all metrics, workflows, troubleshooting

### Reference (as needed)

- **CALIBRATION_SUMMARY.txt** - Quick lookup guide
- This file - Navigation index

## 🎮 Keyboard Controls

| Key | Action |
|-----|--------|
| `1-5` | Select gesture |
| `SPACE` | Record sample |
| `s` | Show statistics (terminal) |
| `a` | Show analysis (pop-up) |
| `c` | Clear data |
| `q` | Quit |

## 📊 What Gets Collected

17 distance metrics per gesture sample:

**Finger Extensions** (5 metrics)

- How extended each finger is (tip to PIP joint)
- thumb_extension, index_extension, middle_extension, ring_extension, pinky_extension

**Finger-to-Palm Distances** (5 metrics)

- Distance from each finger tip to palm center
- thumb_to_palm, index_to_palm, middle_to_palm, ring_to_palm, pinky_to_palm

**Finger-to-Finger Distances** (4 metrics)

- Spacing between adjacent fingers
- thumb_index_dist, index_middle_dist, middle_ring_dist, ring_pinky_dist

**Hand Geometry** (3 metrics)

- Overall hand shape and position
- thumb_above_palm, hand_width, hand_height

## 📈 How to Interpret Statistics

Example output:

```
thumb_extension: min=0.080 max=0.120 mean=0.095 std=0.012
```

| Term | Meaning | Use |
|------|---------|-----|
| min | Smallest value | Edge case |
| max | Largest value | Edge case |
| mean | Average ← | **Use this as threshold** |
| std | Variation | Consistency measure |

## 🔄 Complete Workflow

### Phase 1: Collect Data

1. `python3 calibrate_gestures.py`
2. Select gesture (press 1-5)
3. Record 15-30 samples per gesture (move hand around between samples)
4. Press 's' to view statistics
5. Press 'q' to quit
6. Data saved to `gesture_samples/samples.json` and `samples.csv`

### Phase 2: Analyze Data

Option A (Interactive):

- During collection: press 's' to see statistics

Option B (Batch):

- `python3 analyze_calibration.py --recommend`

Option C (Visual):

- Open `gesture_samples/samples.csv` in Excel
- Use `AVERAGE()` function on metric columns

### Phase 3: Update Code

1. Open `gesture_detector.py`
2. Edit lines 84-86:

   ```python
   EXTENDED_THRESHOLD = 0.095  # From your "extended" gesture mean
   CURLED_THRESHOLD = 0.025    # From your "fist" gesture mean
   PINCH_THRESHOLD = 0.035     # From your "pinch" gesture mean
   ```

3. Save file

### Phase 4: Test

1. `python3 main.py`
2. Test all 5 gestures
3. Verify accuracy improved
4. If not perfect, collect more samples and repeat

## ✅ Expected Improvements

### Before Calibration

- ✗ Fist detected as "open hand"
- ✗ Peace detected as "open hand"
- ✗ Generic thresholds

### After Calibration

- ✓ Fist correctly detected
- ✓ Peace correctly detected
- ✓ Personalized thresholds

## 💾 Output Files

**gesture_samples/samples.json**

- Complete raw data
- All 17 metrics per sample
- Human-readable format
- Timestamp tracking

**gesture_samples/samples.csv**

- Excel/Sheets compatible
- One row per sample
- Easy to pivot and analyze
- Share with colleagues

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| No hand detected | Move closer, check lighting, ensure hand visible |
| High std dev (>0.04) | Perform gestures more consistently |
| Stats look wrong | Collect more samples (20+ per gesture) |
| Threshold still doesn't work | Collect more data, use gesture-specific thresholds |
| Can't distinguish two gestures | Look for metrics that separate them |

## 💡 Pro Tips

1. **Collect generous samples**: 20-30 per gesture = better statistics
2. **Vary your performance**: Different angles, distances, positions between samples
3. **Be natural**: Don't exaggerate gestures, use realistic movements
4. **Watch the screen**: Verify hand is detected and metrics are updating
5. **Consistent lighting**: Use same conditions as live testing
6. **Use the mean**: Always use the mean value, not min/max/std
7. **Test incrementally**: Update one threshold at a time, test each change

## 📖 Documentation Map

```
CALIBRATION_QUICKSTART.txt ← START HERE (2 min)
        ↓
CALIBRATION.md ← Complete guide (10 min)
        ↓
CALIBRATION_SUMMARY.txt ← Reference (as needed)
        ↓
This file (CALIBRATION_INDEX.md) ← Navigation
```

## 🎯 Next Steps

1. **Read**: CALIBRATION_QUICKSTART.txt
2. **Run**: `python3 calibrate_gestures.py`
3. **Collect**: 20+ samples for each gesture
4. **Analyze**: Press 's' or run `analyze_calibration.py --recommend`
5. **Update**: Edit gesture_detector.py lines 84-86
6. **Test**: Run `python3 main.py`
7. **Verify**: All gestures recognized correctly
8. **Done**: Enjoy your personalized gesture recognition!

## ⏱️ Expected Timeline

- Reading guides: 5-10 minutes
- Collecting samples: 10 minutes
- Analysis: 2 minutes
- Code update: 2 minutes
- Testing: 5 minutes
- **Total: ~25-35 minutes**

## 🚀 Start Command

```bash
python3 calibrate_gestures.py
```

Then follow CALIBRATION_QUICKSTART.txt!

---

**Status**: Ready to use
**Last Updated**: May 2025
**Purpose**: Personalized gesture recognition threshold tuning
