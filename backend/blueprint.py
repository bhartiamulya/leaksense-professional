import json
import numpy as np
from typing import Dict, List, Any, Tuple
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
import io
import base64
from technical_blueprint import TechnicalBlueprintGenerator

class BlueprintGenerator:
    def __init__(self):
        self.blueprint_width = 800
        self.blueprint_height = 600
        self.room_layouts = self._load_room_layouts()
        self.technical_generator = TechnicalBlueprintGenerator()
        
    def generate_overlay(self, detection_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate blueprint overlay with detected defects"""
        defects = detection_result.get("defects", [])
        image_dims = detection_result.get("image_dimensions", {"width": 640, "height": 480})
        
        
        blueprint_data = self._generate_base_blueprint()
        
        
        mapped_defects = self._map_defects_to_blueprint(defects, image_dims)
        
       
        blueprint_data["defect_markers"] = mapped_defects
        
        structural_analysis = detection_result.get("structural_analysis", {})
        blueprint_image = self.technical_generator.create_technical_blueprint(defects, structural_analysis)
        
        layers = self._generate_layer_data(mapped_defects)
        
        return {
            "blueprint_data": blueprint_data,
            "blueprint_image": blueprint_image,
            "layers": layers,
            "defect_zones": self._identify_defect_zones(mapped_defects),
            "recommendations": self._generate_spatial_recommendations(mapped_defects)
        }
    
    def _generate_base_blueprint(self) -> Dict[str, Any]:
        """Generate base room blueprint structure"""
        return {
            "room_type": "standard_room",
            "dimensions": {
                "width": self.blueprint_width,
                "height": self.blueprint_height
            },
            "walls": [
                {"start": [50, 50], "end": [750, 50], "type": "exterior"},
                {"start": [750, 50], "end": [750, 550], "type": "exterior"},
                {"start": [750, 550], "end": [50, 550], "type": "exterior"},
                {"start": [50, 550], "end": [50, 50], "type": "exterior"}
            ],
            "structural_elements": [
                {"type": "beam", "position": [400, 50], "size": [200, 20]},
                {"type": "column", "position": [200, 200], "size": [20, 20]},
                {"type": "column", "position": [600, 200], "size": [20, 20]}
            ],
            "plumbing": [
                {"type": "main_line", "path": [[100, 100], [700, 100]]},
                {"type": "branch", "path": [[300, 100], [300, 400]]},
                {"type": "joint", "position": [300, 100], "size": 10},
                {"type": "joint", "position": [500, 100], "size": 10}
            ],
            "electrical": [
                {"type": "main_cable", "path": [[75, 75], [725, 75]]},
                {"type": "outlet", "position": [150, 500], "size": 15},
                {"type": "outlet", "position": [650, 500], "size": 15}
            ]
        }
    
    def _map_defects_to_blueprint(self, defects: List[Dict[str, Any]], image_dims: Dict[str, int]) -> List[Dict[str, Any]]:
        """Map image coordinates to blueprint coordinates"""
        mapped_defects = []
        
        img_width = image_dims["width"]
        img_height = image_dims["height"]
        
        
        bp_room_x = 50
        bp_room_y = 50
        bp_room_width = 700
        bp_room_height = 500
        
        for defect in defects:
            center = defect.get("center", [0, 0])
            bbox = defect.get("bbox", [0, 0, 100, 100])
            
           
            bp_x = bp_room_x + (center[0] / img_width) * bp_room_width
            bp_y = bp_room_y + (center[1] / img_height) * bp_room_height
            
           
            wall_location = self._determine_wall_location(center, img_width, img_height)
            
            mapped_defect = {
                "type": defect["type"],
                "confidence": defect["confidence"],
                "severity": defect["severity"],
                "blueprint_position": [bp_x, bp_y],
                "wall_location": wall_location,
                "size": self._calculate_marker_size(defect.get("area", 100)),
                "original_bbox": bbox,
                "zone": self._identify_structural_zone(bp_x, bp_y)
            }
            
            mapped_defects.append(mapped_defect)
        
        return mapped_defects
    
    def _determine_wall_location(self, center: List[int], img_width: int, img_height: int) -> str:
        """Determine which wall/surface the defect is on"""
        x, y = center
        
       
        if y < img_height * 0.2:
            return "ceiling"
        elif y > img_height * 0.8:
            return "floor_junction"
        elif x < img_width * 0.2:
            return "left_wall"
        elif x > img_width * 0.8:
            return "right_wall"
        else:
            return "center_wall"
    
    def _identify_structural_zone(self, bp_x: float, bp_y: float) -> str:
        """Identify structural zone based on blueprint position"""
        
        if bp_y < 150: 
            if 350 < bp_x < 450:
                return "beam_area"
            else:
                return "ceiling_area"
        elif 180 < bp_x < 220 or 580 < bp_x < 620: 
            return "column_area"
        elif bp_y < 120: 
            return "plumbing_area"
        else:
            return "general_wall_area"
    
    def _calculate_marker_size(self, area: float) -> int:
        """Calculate marker size based on defect area"""
        if area < 500:
            return 8
        elif area < 2000:
            return 12
        else:
            return 16
    
    def _create_blueprint_visualization(self, blueprint_data: Dict[str, Any]) -> str:
        """Create visual blueprint with defects marked"""
        fig, ax = plt.subplots(1, 1, figsize=(12, 9))
        ax.set_xlim(0, self.blueprint_width)
        ax.set_ylim(0, self.blueprint_height)
        ax.set_aspect('equal')
        
      
        ax.set_facecolor('#f8f9fa')
        fig.patch.set_facecolor('white')
        
      
        for wall in blueprint_data["walls"]:
            start, end = wall["start"], wall["end"]
            ax.plot([start[0], end[0]], [start[1], end[1]], 
                   'k-', linewidth=3, solid_capstyle='round')
        
       
        for element in blueprint_data["structural_elements"]:
            pos = element["position"]
            size = element["size"]
            
            if element["type"] == "beam":
                rect = Rectangle((pos[0] - size[0]//2, pos[1] - size[1]//2), 
                               size[0], size[1], facecolor='gray', alpha=0.7)
                ax.add_patch(rect)
                ax.text(pos[0], pos[1], 'BEAM', ha='center', va='center', fontsize=8)
            
            elif element["type"] == "column":
                rect = Rectangle((pos[0] - size[0]//2, pos[1] - size[1]//2), 
                               size[0], size[1], facecolor='darkgray', alpha=0.8)
                ax.add_patch(rect)
        
        for plumbing in blueprint_data["plumbing"]:
            if plumbing["type"] == "main_line":
                path = plumbing["path"]
                for i in range(len(path) - 1):
                    ax.plot([path[i][0], path[i+1][0]], [path[i][1], path[i+1][1]], 
                           'b-', linewidth=2, alpha=0.7)
            
            elif plumbing["type"] == "branch":
                path = plumbing["path"]
                for i in range(len(path) - 1):
                    ax.plot([path[i][0], path[i+1][0]], [path[i][1], path[i+1][1]], 
                           'b--', linewidth=2, alpha=0.7)
            
            elif plumbing["type"] == "joint":
                pos = plumbing["position"]
                circle = Circle(pos, plumbing["size"], facecolor='blue', alpha=0.8)
                ax.add_patch(circle)
        
        defect_colors = {
            "crack": "red",
            "water_stain": "orange", 
            "damp_patch": "blue",
            "paint_bubble": "green"
        }
        
        for defect in blueprint_data.get("defect_markers", []):
            pos = defect["blueprint_position"]
            color = defect_colors.get(defect["type"], "purple")
            size = defect["size"]
            
           
            circle = Circle(pos, size, facecolor=color, alpha=0.8, edgecolor='black')
            ax.add_patch(circle)
            
          
            if defect["severity"] == "severe":
               
                triangle_size = size * 1.5
                triangle = patches.RegularPolygon(pos, 3, radius=triangle_size, 
                                                facecolor='red', alpha=0.9, 
                                                edgecolor='darkred', linewidth=2)
                ax.add_patch(triangle)
        
        ax.set_title('Structural Defect Analysis - Blueprint View', fontsize=16, fontweight='bold')
        
        
        legend_elements = []
        for defect_type, color in defect_colors.items():
            legend_elements.append(plt.Line2D([0], [0], marker='o', color='w', 
                                            markerfacecolor=color, markersize=10, 
                                            label=defect_type.replace('_', ' ').title()))
        
        ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(0.98, 0.98))
       
        ax.set_xticks([])
        ax.set_yticks([])
        
       
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return image_base64
    
    def _generate_layer_data(self, mapped_defects: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate layer data for interactive blueprint"""
        layers = {
            "structural": {
                "name": "Structural Elements",
                "visible": True,
                "elements": [
                    {"type": "beam", "position": [400, 50], "size": [200, 20]},
                    {"type": "column", "position": [200, 200], "size": [20, 20]},
                    {"type": "column", "position": [600, 200], "size": [20, 20]}
                ]
            },
            "plumbing": {
                "name": "Plumbing System",
                "visible": True,
                "elements": [
                    {"type": "main_line", "path": [[100, 100], [700, 100]]},
                    {"type": "branch", "path": [[300, 100], [300, 400]]},
                    {"type": "joint", "position": [300, 100], "size": 10},
                    {"type": "joint", "position": [500, 100], "size": 10}
                ]
            },
            "electrical": {
                "name": "Electrical System",
                "visible": False,
                "elements": [
                    {"type": "main_cable", "path": [[75, 75], [725, 75]]},
                    {"type": "outlet", "position": [150, 500], "size": 15},
                    {"type": "outlet", "position": [650, 500], "size": 15}
                ]
            },
            "defects": {
                "name": "Detected Defects",
                "visible": True,
                "elements": mapped_defects
            }
        }
        
        return layers
    
    def _identify_defect_zones(self, mapped_defects: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Identify high-risk zones based on defect clustering"""
        zones = []
        
       
        defect_clusters = self._cluster_defects(mapped_defects)
        
        for i, cluster in enumerate(defect_clusters):
            if len(cluster) > 1:  
                center_x = sum(d["blueprint_position"][0] for d in cluster) / len(cluster)
                center_y = sum(d["blueprint_position"][1] for d in cluster) / len(cluster)
                
              
                zone_type = self._classify_zone_risk(cluster)
                
                zones.append({
                    "id": f"zone_{i}",
                    "center": [center_x, center_y],
                    "defect_count": len(cluster),
                    "risk_level": zone_type,
                    "defect_types": list(set(d["type"] for d in cluster)),
                    "radius": self._calculate_zone_radius(cluster)
                })
        
        return zones
    
    def _cluster_defects(self, defects: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Simple clustering of defects by proximity"""
        if not defects:
            return []
        
        clusters = []
        used = set()
        
        for i, defect in enumerate(defects):
            if i in used:
                continue
                
            cluster = [defect]
            used.add(i)
            
            pos1 = defect["blueprint_position"]
            
            for j, other_defect in enumerate(defects):
                if j in used:
                    continue
                    
                pos2 = other_defect["blueprint_position"]
                distance = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
                
                if distance < 100:  # Within 100 units
                    cluster.append(other_defect)
                    used.add(j)
            
            clusters.append(cluster)
        
        return clusters
    
    def _classify_zone_risk(self, cluster: List[Dict[str, Any]]) -> str:
        """Classify risk level of a defect zone"""
        severity_scores = {"minor": 1, "moderate": 2, "severe": 3}
        total_score = sum(severity_scores.get(d["severity"], 1) for d in cluster)
        
        if total_score >= 6 or any(d["severity"] == "severe" for d in cluster):
            return "high_risk"
        elif total_score >= 3:
            return "medium_risk"
        else:
            return "low_risk"
    
    def _calculate_zone_radius(self, cluster: List[Dict[str, Any]]) -> float:
        """Calculate radius of defect zone"""
        if len(cluster) == 1:
            return 30
        
        positions = [d["blueprint_position"] for d in cluster]
        center_x = sum(pos[0] for pos in positions) / len(positions)
        center_y = sum(pos[1] for pos in positions) / len(positions)
        
        max_distance = max(
            np.sqrt((pos[0] - center_x)**2 + (pos[1] - center_y)**2) 
            for pos in positions
        )
        
        return max(max_distance + 20, 40)
    
    def _generate_spatial_recommendations(self, mapped_defects: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate spatial-based recommendations"""
        recommendations = []
        
        
        structural_defects = [d for d in mapped_defects if d["zone"] in ["beam_area", "column_area"]]
        if structural_defects:
            recommendations.append({
                "type": "structural_inspection",
                "priority": "high",
                "message": "Defects detected near structural elements. Professional structural assessment recommended.",
                "affected_defects": len(structural_defects)
            })
        
        
        plumbing_defects = [d for d in mapped_defects if d["zone"] == "plumbing_area"]
        if plumbing_defects:
            recommendations.append({
                "type": "plumbing_inspection", 
                "priority": "medium",
                "message": "Water-related defects near plumbing lines. Check for leaks and joint integrity.",
                "affected_defects": len(plumbing_defects)
            })
        
       
        clusters = self._cluster_defects(mapped_defects)
        high_density_clusters = [c for c in clusters if len(c) > 2]
        if high_density_clusters:
            recommendations.append({
                "type": "area_treatment",
                "priority": "medium", 
                "message": f"Multiple defects clustered in {len(high_density_clusters)} area(s). Consider comprehensive area treatment.",
                "affected_areas": len(high_density_clusters)
            })
        
        return recommendations
    
    def _load_room_layouts(self) -> Dict[str, Any]:
        """Load predefined room layouts"""
        return {
            "standard_room": {
                "width": 800,
                "height": 600,
                "walls": 4,
                "has_plumbing": True,
                "has_electrical": True
            }
        }
