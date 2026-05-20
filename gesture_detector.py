"""
Gesture detection module using MediaPipe Hand Landmarker (new API).
Detects predefined hand gestures: thumbs up, peace, fist, open hand, pinch.
"""

import numpy as np
import cv2
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import mediapipe as mp


class GestureDetector:
    """Detects hand gestures using MediaPipe Hand Landmarker."""
    
    def __init__(self):
        """Initialize MediaPipe Hand Landmarker."""
        # Create Hand Landmarker with default model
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
        except Exception as e:
            # Fallback: try without model path (uses default bundled model)
            options = HandLandmarkerOptions(
                base_options=BaseOptions(),
                running_mode=RunningMode.VIDEO,
                num_hands=1,
                min_hand_detection_confidence=0.5,
                min_hand_presence_confidence=0.5,
                min_tracking_confidence=0.5
            )
            self.hand_landmarker = HandLandmarker.create_from_options(options)
        
        self.frame_idx = 0
        
    def detect_gesture(self, landmarks):
        """
        Optimized gesture classification with better thresholds.
        
        Args:
            landmarks: List of 21 hand landmarks
            
        Returns:
            str: Gesture name
        """
        if landmarks is None or len(landmarks) < 21:
            return 'none'
        
        # Extract key points
        def get_coords(lm):
            if hasattr(lm, 'x'):
                return (lm.x, lm.y, lm.z)
            return tuple(lm)
        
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
        
        def distance(p1, p2):
            return np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)
        
        # Pre-calculate all distances (optimization)
        d_thumb = distance(thumb_tip, thumb_ip)
        d_index = distance(index_tip, index_pip)
        d_middle = distance(middle_tip, middle_pip)
        d_ring = distance(ring_tip, ring_pip)
        d_pinky = distance(pinky_tip, pinky_pip)
        
        thumb_index_dist = distance(thumb_tip, index_tip)
        index_middle_dist = distance(index_tip, middle_tip)
        thumb_middle_dist = distance(thumb_tip, middle_tip)
        
        print("\n=== thumb dist: ", d_thumb)
        print("=== index dist: ", d_index)
        print("=== middle dist: ", d_middle)
        print("=== ring dist: ", d_ring)
        print("=== pinky dist: ", d_pinky)
        print("=== == index middle dist: ", d_pinky)
        
        # OPTIMIZED THRESHOLDS
        EXTENDED = 0.09   # Increased from 0.05
        CURLED = 0.07    # Slightly increased from 0.03
        PINCH = 0.08
        
        # === FIST (Most Specific - Check First) ===
        if (d_thumb < CURLED and d_index < CURLED and d_middle < CURLED and
            d_ring < CURLED and d_pinky < CURLED):
            return 'fist'
        
        # === PINCH (Very Specific) ===
        if (thumb_index_dist < PINCH and d_middle > EXTENDED and
            d_ring > EXTENDED and d_pinky > EXTENDED):
            return 'pinch'
        
        # === THUMBS UP (Specific) ===
        thumb_above_palm = thumb_tip[1] < palm_center[1] - 0.05
        if (d_thumb > 0.07 and
            d_index < CURLED and d_middle < CURLED and
            d_ring < CURLED and d_pinky < CURLED):
            return 'thumbs_up'
        
        # === PEACE (Specific: V shape) ===
        if (d_index > EXTENDED and d_middle > EXTENDED
            and index_middle_dist > 0.12 and
            d_ring < CURLED and d_pinky < CURLED):
            return 'peace'
        
        # === OPEN HAND (Generic - Check Last) ===
        if (d_thumb > EXTENDED and d_index > EXTENDED and
            d_middle > EXTENDED and d_ring > EXTENDED and
            d_pinky > EXTENDED):
            return 'open_hand'
        
        return 'none'
    
    def process_frame(self, frame):
        """
        Process a video frame and detect gestures.
        
        Args:
            frame: Input frame (BGR format from OpenCV)
            
        Returns:
            tuple: (detected_gesture, landmarks, frame_with_hands)
        """
        gesture = 'none'
        landmarks = None
        
        try:
            # Convert BGR to RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, c = frame_rgb.shape
            
            # Convert to MediaPipe Image
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
            
            # Detect hand landmarks
            detection_result = self.hand_landmarker.detect_for_video(mp_image, self.frame_idx)
            self.frame_idx += 1
            
            # Process results
            if detection_result.hand_landmarks and len(detection_result.hand_landmarks) > 0:
                hand_landmarks = detection_result.hand_landmarks[0]
                landmarks = hand_landmarks
                gesture = self.detect_gesture(landmarks)
                
                print("=== getsure: ", gesture)
                
                # Draw hand skeleton on frame
                frame = self._draw_landmarks(frame, hand_landmarks, (h, w))
        
        except Exception as e:
            # Silent fail - continue with 'none' gesture
            pass
        
        return gesture, landmarks, frame
    
    def _draw_landmarks(self, frame, hand_landmarks, frame_shape):
        """Draw hand landmarks on frame."""
        h, w = frame_shape
        
        try:
            # Draw landmarks as circles
            for landmark in hand_landmarks:
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)
            
            # Draw connections between landmarks
            HAND_CONNECTIONS = [
                (0, 1), (1, 2), (2, 3), (3, 4),  # Thumb
                (0, 5), (5, 6), (6, 7), (7, 8),  # Index
                (0, 9), (9, 10), (10, 11), (11, 12),  # Middle
                (0, 13), (13, 14), (14, 15), (15, 16),  # Ring
                (0, 17), (17, 18), (18, 19), (19, 20),  # Pinky
                (5, 9), (9, 13), (13, 17),  # Palm connections
            ]
            
            for start, end in HAND_CONNECTIONS:
                if start < len(hand_landmarks) and end < len(hand_landmarks):
                    start_lm = hand_landmarks[start]
                    end_lm = hand_landmarks[end]
                    x1, y1 = int(start_lm.x * w), int(start_lm.y * h)
                    x2, y2 = int(end_lm.x * w), int(end_lm.y * h)
                    cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 1)
        
        except Exception:
            pass
        
        return frame
    
    def close(self):
        """Clean up resources."""
        pass
