from typing import Dict, List, Any
import json
from datetime import datetime

class DiagnosticEngine:
    def __init__(self):
        self.rules = self._load_diagnostic_rules()
        self.repair_suggestions = self._load_repair_suggestions()
    
    def diagnose(self, detection_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate diagnosis based on detection results"""
        defects = detection_result.get("defects", [])
        
        if not defects:
            return {
                "overall_assessment": "No defects detected",
                "confidence": 1.0,
                "severity": "none",
                "probable_causes": [],
                "repair_suggestions": [],
                "priority": "low"
            }
        
        
        diagnoses = []
        overall_severity = "minor"
        max_confidence = 0.0
        
        for defect in defects:
            diagnosis = self._diagnose_single_defect(defect)
            diagnoses.append(diagnosis)
            
          
            if diagnosis["confidence"] > max_confidence:
                max_confidence = diagnosis["confidence"]
            
            if self._severity_level(diagnosis["severity"]) > self._severity_level(overall_severity):
                overall_severity = diagnosis["severity"]
        
    
        overall_assessment = self._generate_overall_assessment(diagnoses)
        
      
        priority = self._determine_priority(overall_severity, len(defects))
        
   
        all_causes = []
        all_suggestions = []
        
        for diagnosis in diagnoses:
            all_causes.extend(diagnosis["probable_causes"])
            all_suggestions.extend(diagnosis["repair_suggestions"])
        
     
        unique_causes = list(dict.fromkeys(all_causes))
        unique_suggestions = list(dict.fromkeys(all_suggestions))
        
        return {
            "overall_assessment": overall_assessment,
            "confidence": max_confidence,
            "severity": overall_severity,
            "probable_causes": unique_causes,
            "repair_suggestions": unique_suggestions,
            "priority": priority,
            "individual_diagnoses": diagnoses,
            "defect_count": len(defects),
            "timestamp": datetime.now().isoformat()
        }
    
    def _diagnose_single_defect(self, defect: Dict[str, Any]) -> Dict[str, Any]:
        """Diagnose a single defect"""
        defect_type = defect.get("type", "unknown")
        location = self._determine_location(defect)
        severity = defect.get("severity", "minor")
        area = defect.get("area", 0)
        
     
        rule_key = f"{defect_type}_{location}"
        diagnosis_rule = self.rules.get(rule_key, self.rules.get(defect_type, {}))
        
      
        probable_causes = diagnosis_rule.get("causes", [f"Unknown cause for {defect_type}"])
        base_suggestions = diagnosis_rule.get("suggestions", ["Consult a professional"])
        
      
        adjusted_causes = self._adjust_causes_for_severity(probable_causes, severity, area)
        adjusted_suggestions = self._adjust_suggestions_for_severity(base_suggestions, severity)
        
        return {
            "defect_type": defect_type,
            "location": location,
            "severity": severity,
            "confidence": defect.get("confidence", 0.5),
            "probable_causes": adjusted_causes,
            "repair_suggestions": adjusted_suggestions,
            "urgency": self._calculate_urgency(severity, defect_type)
        }
    
    def _determine_location(self, defect: Dict[str, Any]) -> str:
        """Determine defect location based on coordinates"""
        center = defect.get("center", [0, 0])
        bbox = defect.get("bbox", [0, 0, 100, 100])
        
        
        x, y = center
        width = bbox[2] - bbox[0]
        height = bbox[3] - bbox[1]
        
      
        if y < 100:  # Top area
            return "ceiling"
        elif y > 350:  # Bottom area
            return "floor_junction"
        elif x < 100:  # Left side
            return "wall_corner"
        elif x > 540:  # Right side
            return "wall_corner"
        else:
            return "wall_center"
    
    def _load_diagnostic_rules(self) -> Dict[str, Dict[str, List[str]]]:
        """Load diagnostic rules for different defect types and locations"""
        return {
            "crack_ceiling": {
                "causes": [
                    "Thermal expansion and contraction",
                    "Structural settlement",
                    "Water damage from above",
                    "Poor construction joints"
                ],
                "suggestions": [
                    "Inspect roof for leaks",
                    "Apply flexible sealant to cracks",
                    "Monitor for expansion over time",
                    "Check structural integrity"
                ]
            },
            "crack_wall_corner": {
                "causes": [
                    "Foundation settlement",
                    "Thermal stress at joints",
                    "Poor construction practices",
                    "Structural movement"
                ],
                "suggestions": [
                    "Monitor crack width over time",
                    "Apply structural repair compound",
                    "Investigate foundation issues",
                    "Consult structural engineer if expanding"
                ]
            },
            "crack_wall_center": {
                "causes": [
                    "Drying shrinkage of materials",
                    "Minor structural movement",
                    "Temperature fluctuations",
                    "Poor surface preparation"
                ],
                "suggestions": [
                    "Fill crack with appropriate filler",
                    "Repaint after repair",
                    "Monitor for recurrence",
                    "Improve ventilation if needed"
                ]
            },
            "water_stain_ceiling": {
                "causes": [
                    "Roof leak above",
                    "Plumbing leak in upper floor",
                    "Condensation issues",
                    "Poor waterproofing"
                ],
                "suggestions": [
                    "Locate and fix source of water",
                    "Inspect roof and gutters",
                    "Check plumbing connections above",
                    "Improve ventilation to reduce condensation"
                ]
            },
            "water_stain_wall_center": {
                "causes": [
                    "Plumbing leak behind wall",
                    "External water penetration",
                    "Condensation from poor insulation",
                    "Rising damp"
                ],
                "suggestions": [
                    "Check plumbing lines behind wall",
                    "Inspect external wall for cracks",
                    "Improve wall insulation",
                    "Install moisture barrier if needed"
                ]
            },
            "damp_patch_ceiling": {
                "causes": [
                    "Condensation from poor ventilation",
                    "Minor leak from above",
                    "High humidity levels",
                    "Insulation problems"
                ],
                "suggestions": [
                    "Improve ventilation in room",
                    "Check for minor leaks above",
                    "Use dehumidifier",
                    "Inspect and upgrade insulation"
                ]
            },
            "damp_patch_wall_corner": {
                "causes": [
                    "Poor ventilation in corner",
                    "Thermal bridging",
                    "External water penetration",
                    "Plumbing leak nearby"
                ],
                "suggestions": [
                    "Improve air circulation",
                    "Check external sealing",
                    "Inspect nearby plumbing",
                    "Consider corner insulation upgrade"
                ]
            },
            "paint_bubble": {
                "causes": [
                    "Moisture trapped under paint",
                    "Poor surface preparation",
                    "Application over damp surface",
                    "Low-quality paint or primer"
                ],
                "suggestions": [
                    "Remove loose paint and bubbles",
                    "Allow surface to dry completely",
                    "Apply quality primer before repainting",
                    "Address underlying moisture issues"
                ]
            }
        }
    
    def _load_repair_suggestions(self) -> Dict[str, List[str]]:
        """Load repair suggestions based on severity"""
        return {
            "minor": [
                "Monitor condition regularly",
                "Apply preventive maintenance",
                "Address during next renovation cycle"
            ],
            "moderate": [
                "Schedule repair within 1-3 months",
                "Take preventive measures immediately",
                "Consider professional assessment"
            ],
            "severe": [
                "Address immediately",
                "Consult professional contractor",
                "May require structural assessment",
                "Prevent further damage"
            ]
        }
    
    def _adjust_causes_for_severity(self, causes: List[str], severity: str, area: float) -> List[str]:
        """Adjust probable causes based on severity and area"""
        adjusted_causes = causes.copy()
        
        if severity == "severe" or area > 5000:
            adjusted_causes.insert(0, "Significant structural or water damage")
        elif severity == "moderate":
            adjusted_causes.insert(0, "Progressive deterioration")
        
        return adjusted_causes
    
    def _adjust_suggestions_for_severity(self, suggestions: List[str], severity: str) -> List[str]:
        """Adjust repair suggestions based on severity"""
        severity_suggestions = self.repair_suggestions.get(severity, [])
        return severity_suggestions + suggestions
    
    def _calculate_urgency(self, severity: str, defect_type: str) -> str:
        """Calculate repair urgency"""
        urgency_matrix = {
            ("severe", "crack"): "immediate",
            ("severe", "water_stain"): "immediate",
            ("moderate", "crack"): "high",
            ("moderate", "water_stain"): "high",
            ("moderate", "damp_patch"): "medium",
            ("minor", "crack"): "low",
            ("minor", "water_stain"): "medium",
            ("minor", "damp_patch"): "low",
            ("minor", "paint_bubble"): "low"
        }
        
        return urgency_matrix.get((severity, defect_type), "medium")
    
    def _severity_level(self, severity: str) -> int:
        """Convert severity to numeric level for comparison"""
        levels = {"minor": 1, "moderate": 2, "severe": 3}
        return levels.get(severity, 1)
    
    def _determine_priority(self, overall_severity: str, defect_count: int) -> str:
        """Determine overall priority based on severity and count"""
        if overall_severity == "severe" or defect_count > 5:
            return "high"
        elif overall_severity == "moderate" or defect_count > 2:
            return "medium"
        else:
            return "low"
    
    def _generate_overall_assessment(self, diagnoses: List[Dict[str, Any]]) -> str:
        """Generate human-readable overall assessment"""
        if not diagnoses:
            return "No structural issues detected."
        
        defect_types = [d["defect_type"] for d in diagnoses]
        severity_levels = [d["severity"] for d in diagnoses]
        
        
        type_counts = {}
        for defect_type in defect_types:
            type_counts[defect_type] = type_counts.get(defect_type, 0) + 1
        
       
        assessment_parts = []
        
        if "severe" in severity_levels:
            assessment_parts.append("Critical structural issues detected requiring immediate attention.")
        elif "moderate" in severity_levels:
            assessment_parts.append("Moderate structural concerns identified.")
        else:
            assessment_parts.append("Minor structural issues detected.")
        
      
        for defect_type, count in type_counts.items():
            if count == 1:
                assessment_parts.append(f"Found 1 {defect_type.replace('_', ' ')}.")
            else:
                assessment_parts.append(f"Found {count} {defect_type.replace('_', ' ')}s.")
        
        return " ".join(assessment_parts)
