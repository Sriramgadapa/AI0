"""
Defect Detection Module (Mock Cortex Vision LLM)
Simulates AI-powered visual analysis of frames
"""

import numpy as np
import cv2
from typing import List, Dict, Any
import json


class MockDefectDetector:
    """
    Simulates Cortex Vision LLM analysis.
    Maps visual cues (color, texture) to defect types.
    """
    
    def __init__(self):
        # Defect profile mapping
        self.defect_profiles = {
            'mold': {
                'keywords': ['dark spots', 'discoloration', 'moisture'],
                'color_range': [(0, 0, 0), (100, 100, 100)],  # Dark zones
                'severity_base': 4,
                'category': 'Moisture'
            },
            'crack': {
                'keywords': ['linear mark', 'fracture', 'split'],
                'color_range': [(80, 80, 80), (120, 120, 120)],  # Gray lines
                'severity_base': 4,
                'category': 'Structural'
            },
            'rust': {
                'keywords': ['oxidation', 'corrosion', 'discoloration'],
                'color_range': [(0, 100, 200), (100, 200, 255)],  # Orange/brown
                'severity_base': 3,
                'category': 'Structural'
            },
            'water_damage': {
                'keywords': ['staining', 'discoloration', 'soft spots'],
                'color_range': [(50, 50, 50), (150, 150, 150)],  # Brown stains
                'severity_base': 5,
                'category': 'Moisture'
            },
            'electrical_hazard': {
                'keywords': ['exposed wire', 'outlet damage', 'burn marks'],
                'color_range': [(0, 0, 0), (50, 50, 50)],  # Dark burn marks
                'severity_base': 5,
                'category': 'Electrical'
            },
            'paint_peeling': {
                'keywords': ['paint damage', 'surface degradation'],
                'color_range': [(100, 100, 100), (200, 200, 200)],  # Light gray
                'severity_base': 1,
                'category': 'Cosmetic'
            }
        }
    
    def analyze_frame(self, frame: np.ndarray, frame_index: int = 0) -> Dict[str, Any]:
        """
        Analyze a single frame and return detected defects.
        Uses deterministic visual cue detection based on color/texture.
        """
        
        h, w = frame.shape[:2]
        
        # Calculate color histograms to determine dominant colors
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        detected_defects = []
        
        # Check for dark zones (potential mold/electrical damage)
        lower_dark = np.array([0, 0, 0])
        upper_dark = np.array([180, 255, 100])
        mask_dark = cv2.inRange(hsv, lower_dark, upper_dark)
        dark_percentage = (cv2.countNonZero(mask_dark) / (h * w)) * 100
        
        if dark_percentage > 5:  # If 5%+ of frame is dark
            detected_defects.append({
                'type': 'mold' if dark_percentage < 15 else 'electrical_hazard',
                'location': self._get_location(frame_index),
                'severity_1_to_5': 4 if dark_percentage < 15 else 5,
                'confidence': 0.72,
                'reasoning': f'Dark discoloration detected ({dark_percentage:.1f}% of frame)',
                'category': 'Moisture' if dark_percentage < 15 else 'Electrical'
            })
        
        # Check for orange/brown zones (potential rust)
        lower_orange = np.array([5, 100, 100])
        upper_orange = np.array([25, 255, 255])
        mask_orange = cv2.inRange(hsv, lower_orange, upper_orange)
        orange_percentage = (cv2.countNonZero(mask_orange) / (h * w)) * 100
        
        if orange_percentage > 2:
            detected_defects.append({
                'type': 'rust',
                'location': self._get_location(frame_index),
                'severity_1_to_5': 3,
                'confidence': 0.68,
                'reasoning': f'Oxidation/rust pattern detected ({orange_percentage:.1f}% of frame)',
                'category': 'Structural'
            })
        
        # Check for edge density (potential cracks)
        edges = cv2.Canny(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), 50, 150)
        edge_density = (cv2.countNonZero(edges) / (h * w)) * 100
        
        if 2 < edge_density < 8:  # Moderate edge density = potential crack
            detected_defects.append({
                'type': 'crack',
                'location': self._get_location(frame_index),
                'severity_1_to_5': 4,
                'confidence': 0.65,
                'reasoning': f'Linear fracture pattern detected (edge density: {edge_density:.1f}%)',
                'category': 'Structural'
            })
        
        # Light gray zones (potential paint peeling)
        lower_light = np.array([0, 0, 100])
        upper_light = np.array([180, 50, 200])
        mask_light = cv2.inRange(hsv, lower_light, upper_light)
        light_percentage = (cv2.countNonZero(mask_light) / (h * w)) * 100
        
        if 10 < light_percentage < 30:
            detected_defects.append({
                'type': 'paint_peeling',
                'location': self._get_location(frame_index),
                'severity_1_to_5': 1,
                'confidence': 0.58,
                'reasoning': 'Surface degradation/paint damage detected',
                'category': 'Cosmetic'
            })
        
        return {
            'frame_index': frame_index,
            'defects': detected_defects,
            'total_defects': len(detected_defects),
            'dominant_issues': [d['category'] for d in detected_defects]
        }
    
    def _get_location(self, frame_index: int) -> str:
        """Generate a plausible location based on frame."""
        locations = [
            'Upper left corner',
            'Center wall',
            'Lower right area',
            'Upper right corner',
            'Near baseboards',
            'Corner joint',
            'Upper wall',
            'Lower wall section'
        ]
        return locations[frame_index % len(locations)]
    
    def batch_analyze(self, frames: List[np.ndarray]) -> Dict[str, Any]:
        """
        Analyze multiple frames and aggregate results.
        """
        all_defects = []
        defect_categories = {}
        
        for idx, frame in enumerate(frames):
            result = self.analyze_frame(frame, idx)
            all_defects.extend(result['defects'])
            
            for defect in result['defects']:
                category = defect['category']
                if category not in defect_categories:
                    defect_categories[category] = []
                defect_categories[category].append(defect)
        
        return {
            'total_defects': len(all_defects),
            'defects': all_defects,
            'defect_categories': defect_categories,
            'critical_issues': [d for d in all_defects if d['severity_1_to_5'] >= 4]
        }
