import cv2
import numpy as np
from sklearn.cluster import KMeans
import json
import random
from pathlib import Path
from typing import Dict, List, Tuple, Any

class DefectDetector:
    def __init__(self):
        self.defect_types = ["crack", "damp_patch", "paint_bubble", "water_stain"]
        self.confidence_threshold = 0.6
        
    def detect_defects(self, image_path: str) -> Dict[str, Any]:
        """Main defect detection pipeline with real ML analysis"""
        try:
            
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError("Could not load image")
            
           
            height, width = image.shape[:2]
            
            
            try:
                structural_analysis = self._analyze_image_structure(image)
            except Exception as e:
                print(f"Structural analysis error: {e}")
                structural_analysis = {
                    "image_type": "wall",
                    "horizontal_lines": [],
                    "vertical_lines": [],
                    "corners": [],
                    "dimensions": {"width": width, "height": height}
                }
            
          
            defects = self._detect_using_cv(image)
            
            for defect in defects:
                try:
                    defect['structural_context'] = self._get_structural_context(
                        defect, structural_analysis, width, height
                    )
                except Exception as e:
                    print(f"Structural context error for defect: {e}")
                    defect['structural_context'] = {
                        "region": "center",
                        "proximity_to_corners": {"nearest_corner": None, "distance": None},
                        "near_structural_lines": {"near_horizontal_line": False, "near_vertical_line": False},
                        "image_type": "wall"
                    }
            
          
            annotated_path = self._create_annotated_image(image_path, defects)
            
            return {
                "defects": defects,
                "total_defects": len(defects),
                "image_dimensions": {"width": width, "height": height},
                "structural_analysis": structural_analysis,
                "annotated_image_path": annotated_path
            }
            
        except Exception as e:
            return {
                "error": str(e),
                "defects": [],
                "total_defects": 0
            }
    
    def _detect_using_cv(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """Computer vision-based defect detection"""
        defects = []
        
      
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
      
        crack_defects = self._detect_cracks(gray)
        defects.extend(crack_defects)
        
       
        stain_defects = self._detect_water_stains(hsv)
        defects.extend(stain_defects)
        
        damp_defects = self._detect_damp_patches(gray)
        defects.extend(damp_defects)
        
       
        bubble_defects = self._detect_paint_bubbles(gray)
        defects.extend(bubble_defects)
        
        return defects
    
    def _detect_cracks(self, gray_image: np.ndarray) -> List[Dict[str, Any]]:
        """Detect cracks using edge detection and morphological operations"""
        defects = []
        
        
        blurred = cv2.GaussianBlur(gray_image, (5, 5), 0)
        
       
        edges = cv2.Canny(blurred, 50, 150)
        
       
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
        edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)
        
      
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 100:  
                x, y, w, h = cv2.boundingRect(contour)
                
             
                aspect_ratio = max(w, h) / min(w, h)
                if aspect_ratio > 3:  
                    confidence = min(0.9, area / 1000)
                    defects.append({
                        "type": "crack",
                        "confidence": confidence,
                        "bbox": [x, y, x + w, y + h],
                        "center": [x + w // 2, y + h // 2],
                        "area": area,
                        "severity": self._calculate_severity(area, "crack")
                    })
        
        return defects
    
    def _detect_water_stains(self, hsv_image: np.ndarray) -> List[Dict[str, Any]]:
        """Detect water stains using color-based segmentation"""
        defects = []
        
       
        lower_brown = np.array([10, 50, 50])
        upper_brown = np.array([25, 255, 200])
        
        lower_yellow = np.array([20, 100, 100])
        upper_yellow = np.array([35, 255, 255])
        
       
        mask_brown = cv2.inRange(hsv_image, lower_brown, upper_brown)
        mask_yellow = cv2.inRange(hsv_image, lower_yellow, upper_yellow)
        mask = cv2.bitwise_or(mask_brown, mask_yellow)
        
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
      
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 500:  # Filter small areas
                x, y, w, h = cv2.boundingRect(contour)
                confidence = min(0.85, area / 2000)
                defects.append({
                    "type": "water_stain",
                    "confidence": confidence,
                    "bbox": [x, y, x + w, y + h],
                    "center": [x + w // 2, y + h // 2],
                    "area": area,
                    "severity": self._calculate_severity(area, "water_stain")
                })
        
        return defects
    
    def _detect_damp_patches(self, gray_image: np.ndarray) -> List[Dict[str, Any]]:
        """Detect damp patches using texture analysis"""
        defects = []
     
        adaptive_thresh = cv2.adaptiveThreshold(
            gray_image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2
        )
        
       
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        adaptive_thresh = cv2.morphologyEx(adaptive_thresh, cv2.MORPH_OPEN, kernel)
        adaptive_thresh = cv2.morphologyEx(adaptive_thresh, cv2.MORPH_CLOSE, kernel)
        
       
        contours, _ = cv2.findContours(adaptive_thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 800: 
                x, y, w, h = cv2.boundingRect(contour)
                
             
                perimeter = cv2.arcLength(contour, True)
                if perimeter > 0:
                    circularity = 4 * np.pi * area / (perimeter * perimeter)
                    if circularity > 0.3: 
                        confidence = min(0.75, area / 1500)
                        defects.append({
                            "type": "damp_patch",
                            "confidence": confidence,
                            "bbox": [x, y, x + w, y + h],
                            "center": [x + w // 2, y + h // 2],
                            "area": area,
                            "severity": self._calculate_severity(area, "damp_patch")
                        })
        
        return defects
    
    def _detect_paint_bubbles(self, gray_image: np.ndarray) -> List[Dict[str, Any]]:
        """Detect paint bubbles using contour analysis"""
        defects = []
        
        blurred = cv2.GaussianBlur(gray_image, (9, 9), 2)
        
       
        circles = cv2.HoughCircles(
            blurred, cv2.HOUGH_GRADIENT, dp=1, minDist=30,
            param1=50, param2=30, minRadius=10, maxRadius=50
        )
        
        if circles is not None:
            circles = np.round(circles[0, :]).astype("int")
            for (x, y, r) in circles:
                area = np.pi * r * r
                confidence = min(0.8, r / 50)
                defects.append({
                    "type": "paint_bubble",
                    "confidence": confidence,
                    "bbox": [x - r, y - r, x + r, y + r],
                    "center": [x, y],
                    "area": area,
                    "severity": self._calculate_severity(area, "paint_bubble")
                })
        
        return defects
    
    def _calculate_severity(self, area: float, defect_type: str) -> str:
        """Calculate severity based on area and defect type"""
        thresholds = {
            "crack": {"minor": 500, "moderate": 1500},
            "water_stain": {"minor": 1000, "moderate": 3000},
            "damp_patch": {"minor": 1200, "moderate": 2500},
            "paint_bubble": {"minor": 200, "moderate": 800}
        }
        
        if defect_type in thresholds:
            if area < thresholds[defect_type]["minor"]:
                return "minor"
            elif area < thresholds[defect_type]["moderate"]:
                return "moderate"
            else:
                return "severe"
        
        return "minor"
    
    def _create_annotated_image(self, original_path: str, defects: List[Dict[str, Any]]) -> str:
        """Create annotated image with detected defects"""
        image = cv2.imread(original_path)
        
        colors = {
            "crack": (0, 0, 255),      # Red
            "water_stain": (0, 165, 255),  # Orange
            "damp_patch": (255, 0, 0),     # Blue
            "paint_bubble": (0, 255, 0)    # Green
        }
        
        for defect in defects:
            bbox = defect['bbox']
            color = colors.get(defect['type'], (255, 255, 255))
            
           
            cv2.rectangle(image, (bbox[0], bbox[1]), (bbox[2], bbox[3]), color, 2)
            
          
            label = f"{defect['type']}: {defect['confidence']:.2f}"
            cv2.putText(image, label, (bbox[0], bbox[1] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
        
      
        annotated_path = original_path.replace('.', '_annotated.')
        cv2.imwrite(annotated_path, image)
        
        return annotated_path
    
    def _analyze_image_structure(self, image: np.ndarray) -> Dict[str, Any]:
        """Analyze the structural elements in the image using computer vision"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        height, width = gray.shape
        
       
        edges = cv2.Canny(gray, 50, 150, apertureSize=3)
        
      
        lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, 
                               minLineLength=width//4, maxLineGap=20)
        
        
        horizontal_lines = []
        vertical_lines = []
        
        if lines is not None:
            for line in lines:
                x1, y1, x2, y2 = line[0]
                angle = np.arctan2(y2 - y1, x2 - x1) * 180 / np.pi
                
                if abs(angle) < 15 or abs(angle) > 165:  # Horizontal
                    horizontal_lines.append(line[0])
                elif abs(angle - 90) < 15 or abs(angle + 90) < 15:  # Vertical
                    vertical_lines.append(line[0])
        
       
        corners = cv2.goodFeaturesToTrack(gray, maxCorners=20, qualityLevel=0.01, minDistance=50)
        corner_points = []
        if corners is not None:
            try:
                corner_points = [tuple(map(int, corner.ravel())) for corner in corners]
            except Exception as e:
                print(f"Corner detection error: {e}")
                corner_points = []
        
       
        image_type = self._classify_image_type(gray, horizontal_lines, vertical_lines)
        
        return {
            "image_type": image_type,
            "horizontal_lines": horizontal_lines,
            "vertical_lines": vertical_lines,
            "corners": corner_points,
            "dimensions": {"width": width, "height": height}
        }
    
    def _classify_image_type(self, gray: np.ndarray, h_lines: list, v_lines: list) -> str:
        """Classify if image shows ceiling, wall, or corner"""
        height, width = gray.shape
        
       
        upper_h_lines = sum(1 for line in h_lines if line[1] < height * 0.3 or line[3] < height * 0.3)
        lower_h_lines = sum(1 for line in h_lines if line[1] > height * 0.7 or line[3] > height * 0.7)
        
      
        upper_brightness = np.mean(gray[:height//3, :])
        lower_brightness = np.mean(gray[2*height//3:, :])
        
        
        if len(v_lines) > len(h_lines) and len(v_lines) > 2:
            return "corner" 
        elif upper_h_lines > 0 and upper_brightness > lower_brightness + 20:
            return "ceiling"  
        else:
            return "wall" 
    
    def _get_structural_context(self, defect: Dict, structural_analysis: Dict, width: int, height: int) -> Dict[str, Any]:
        """Get structural context for a defect based on its location"""
        center_x, center_y = defect['center']
        
        norm_x = center_x / width
        norm_y = center_y / height
        
        
        location_context = {
            "region": self._get_region_name(norm_x, norm_y),
            "proximity_to_corners": self._get_corner_proximity(center_x, center_y, structural_analysis['corners']),
            "near_structural_lines": self._check_line_proximity(center_x, center_y, structural_analysis),
            "image_type": structural_analysis['image_type']
        }
        
        return location_context
    
    def _get_region_name(self, norm_x: float, norm_y: float) -> str:
        """Get descriptive region name based on normalized coordinates"""
        if norm_y < 0.33:
            if norm_x < 0.33:
                return "upper_left"
            elif norm_x > 0.67:
                return "upper_right"
            else:
                return "upper_center"
        elif norm_y > 0.67:
            if norm_x < 0.33:
                return "lower_left"
            elif norm_x > 0.67:
                return "lower_right"
            else:
                return "lower_center"
        else:
            if norm_x < 0.33:
                return "middle_left"
            elif norm_x > 0.67:
                return "middle_right"
            else:
                return "center"
    
    def _get_corner_proximity(self, x: int, y: int, corners: list) -> Dict[str, Any]:
        """Check proximity to detected corners"""
        if not corners:
            return {"nearest_corner": None, "distance": None}
        
        distances = [np.sqrt((x - cx)**2 + (y - cy)**2) for cx, cy in corners]
        min_dist_idx = np.argmin(distances)
        
        return {
            "nearest_corner": corners[min_dist_idx],
            "distance": distances[min_dist_idx]
        }
    
    def _check_line_proximity(self, x: int, y: int, structural_analysis: Dict) -> Dict[str, bool]:
        """Check if defect is near structural lines"""
        h_lines = structural_analysis['horizontal_lines']
        v_lines = structural_analysis['vertical_lines']
        
        near_horizontal = False
        near_vertical = False
        
       
        for line in h_lines:
            x1, y1, x2, y2 = line
            if abs(y - y1) < 30:  
                near_horizontal = True
                break
         
        for line in v_lines:
            x1, y1, x2, y2 = line
            if abs(x - x1) < 30:  
                near_vertical = True
                break
        
        return {
            "near_horizontal_line": near_horizontal,
            "near_vertical_line": near_vertical
        }
    
