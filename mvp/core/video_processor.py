"""
Video Processing Module for Sentinal AI
Handles video ingestion, keyframe extraction, and quality assessment
"""

import cv2
import numpy as np
from pathlib import Path
from typing import List, Tuple
import tempfile
import os


def calculate_laplacian_variance(image: np.ndarray) -> float:
    """
    Calculate Laplacian variance to measure image sharpness/blur.
    Higher variance = sharper image.
    Lower variance = blurrier image.
    """
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    variance = laplacian.var()
    return variance


def extract_keyframes(video_path: str, 
                     keyframe_interval: float = 2.0,
                     blur_threshold: float = 100.0,
                     max_frames: int = 15) -> Tuple[List[np.ndarray], List[float], List[int]]:
    """
    Extract keyframes from video using Laplacian variance filtering.
    
    Args:
        video_path: Path to MP4 video
        keyframe_interval: Extract 1 frame every N seconds
        blur_threshold: Discard frames with variance < threshold
        max_frames: Maximum frames to extract
    
    Returns:
        Tuple of (frames, blur_scores, timestamps)
    """
    
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        raise ValueError(f"Cannot open video: {video_path}")
    
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(fps * keyframe_interval)
    
    keyframes = []
    blur_scores = []
    timestamps = []
    
    frame_count = 0
    extracted_count = 0
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            break
        
        # Extract every N frames
        if frame_count % frame_interval == 0:
            # Resize for efficiency (max 1280 width)
            h, w = frame.shape[:2]
            if w > 1280:
                scale = 1280 / w
                frame = cv2.resize(frame, (1280, int(h * scale)))
            
            # Calculate sharpness
            blur_score = calculate_laplacian_variance(frame)
            
            # Only keep sharp frames
            if blur_score >= blur_threshold:
                keyframes.append(frame)
                blur_scores.append(blur_score)
                timestamps.append(int(frame_count / fps))
                extracted_count += 1
                
                if extracted_count >= max_frames:
                    break
        
        frame_count += 1
    
    cap.release()
    
    return keyframes, blur_scores, timestamps


def save_frames_to_temp(frames: List[np.ndarray]) -> List[str]:
    """
    Save frames to temporary directory and return file paths.
    """
    temp_dir = tempfile.mkdtemp(prefix="sentinal_frames_")
    frame_paths = []
    
    for idx, frame in enumerate(frames):
        frame_path = os.path.join(temp_dir, f"frame_{idx:03d}.jpg")
        cv2.imwrite(frame_path, frame)
        frame_paths.append(frame_path)
    
    return frame_paths


def get_frame_dimensions(frame: np.ndarray) -> Tuple[int, int]:
    """Get frame width and height."""
    h, w = frame.shape[:2]
    return w, h
