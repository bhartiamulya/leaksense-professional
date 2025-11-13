from typing import Dict, List, Any
from datetime import datetime

class PlumberToolkit:
    def __init__(self):
        self.repair_costs = self._load_repair_costs()
        self.material_costs = self._load_material_costs()
        self.labor_rates = self._load_labor_rates()
        
    def _load_repair_costs(self) -> Dict[str, Dict]:
        """Load typical repair costs for different defect types (in Indian Rupees)"""
        return {
            "water_stain": {
                "minor": {"min": 1500, "max": 3500, "avg": 2500},
                "moderate": {"min": 3500, "max": 8000, "avg": 5750},
                "severe": {"min": 8000, "max": 25000, "avg": 16500}
            },
            "crack": {
                "minor": {"min": 1000, "max": 2500, "avg": 1750},
                "moderate": {"min": 2500, "max": 6000, "avg": 4250},
                "severe": {"min": 6000, "max": 15000, "avg": 10500}
            },
            "damp_patch": {
                "minor": {"min": 2000, "max": 4000, "avg": 3000},
                "moderate": {"min": 4000, "max": 9000, "avg": 6500},
                "severe": {"min": 9000, "max": 20000, "avg": 14500}
            },
            "paint_bubble": {
                "minor": {"min": 800, "max": 1500, "avg": 1150},
                "moderate": {"min": 1500, "max": 3500, "avg": 2500},
                "severe": {"min": 3500, "max": 8000, "avg": 5750}
            }
        }
    
    def _load_material_costs(self) -> Dict[str, float]:
        """Load material costs (in Indian Rupees)"""
        return {
            "pipe_joint_1_2": 85,
            "pipe_joint_3_4": 120,
            "pipe_joint_1": 180,
            "sealant_tube": 65,
            "waterproof_membrane_sqft": 45,
            "drywall_patch_kit": 150,
            "primer_gallon": 350,
            "paint_gallon": 450,
            "caulk_tube": 50,
            "pipe_section_foot": 35
        }
    
    def _load_labor_rates(self) -> Dict[str, float]:
        """Load labor rates per hour (in Indian Rupees)"""
        return {
            "diagnostic": 300,
            "plumbing_repair": 400,
            "drywall_repair": 250,
            "painting": 200,
            "waterproofing": 350,
            "emergency": 600
        }
    
    def estimate_repair_cost(self, defects: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate professional cost estimate"""
        total_min = 0
        total_max = 0
        total_avg = 0
        
        repair_breakdown = []
        
        for defect in defects:
            defect_type = defect.get('type', 'unknown')
            severity = defect.get('severity', 'moderate')
            
            if defect_type in self.repair_costs and severity in self.repair_costs[defect_type]:
                costs = self.repair_costs[defect_type][severity]
                
                repair_item = {
                    "defect_type": defect_type.replace('_', ' ').title(),
                    "severity": severity.title(),
                    "location": defect.get('structural_context', {}).get('region', 'Unknown'),
                    "cost_range": f"₹{costs['min']:,.0f} - ₹{costs['max']:,.0f}",
                    "estimated_cost": costs['avg'],
                    "materials_needed": self._get_materials_for_defect(defect_type, severity),
                    "labor_hours": self._get_labor_hours(defect_type, severity),
                    "urgency": self._get_urgency_level(defect_type, severity)
                }
                
                repair_breakdown.append(repair_item)
                total_min += costs['min']
                total_max += costs['max']
                total_avg += costs['avg']
        
        return {
            "total_estimate": {
                "min": total_min,
                "max": total_max,
                "average": total_avg
            },
            "repair_breakdown": repair_breakdown,
            "additional_costs": {
                "permit_fees": 200 if total_avg > 5000 else 0,
                "disposal_fees": 100 if len(defects) > 2 else 0,
                "travel_charge": 300
            },
            "timeline_estimate": self._estimate_timeline(repair_breakdown),
            "recommendations": self._get_professional_recommendations(defects)
        }
    
    def _get_materials_for_defect(self, defect_type: str, severity: str) -> List[Dict[str, Any]]:
        """Get materials needed for specific defect repair"""
        materials = []
        
        if defect_type == "water_stain":
            materials = [
                {"item": "Waterproof Sealant", "quantity": "1 tube", "cost": 65},
                {"item": "Primer", "quantity": "1 qt", "cost": 120},
                {"item": "Paint", "quantity": "1 qt", "cost": 150}
            ]
            if severity == "severe":
                materials.extend([
                    {"item": "Drywall Patch Kit", "quantity": "1 kit", "cost": 150},
                    {"item": "Pipe Joint", "quantity": "2 pcs", "cost": 240}
                ])
        
        elif defect_type == "crack":
            materials = [
                {"item": "Crack Filler", "quantity": "1 tube", "cost": 85},
                {"item": "Mesh Tape", "quantity": "10 ft", "cost": 40}
            ]
            if severity == "severe":
                materials.append({"item": "Structural Adhesive", "quantity": "1 tube", "cost": 180})
        
        elif defect_type == "damp_patch":
            materials = [
                {"item": "Waterproof Membrane", "quantity": "5 sq ft", "cost": 225},
                {"item": "Dehumidifier Treatment", "quantity": "1 application", "cost": 350}
            ]
        
        return materials
    
    def _get_labor_hours(self, defect_type: str, severity: str) -> Dict[str, float]:
        """Estimate labor hours for repair"""
        base_hours = {
            "water_stain": {"minor": 2, "moderate": 4, "severe": 8},
            "crack": {"minor": 1.5, "moderate": 3, "severe": 6},
            "damp_patch": {"minor": 3, "moderate": 5, "severe": 10},
            "paint_bubble": {"minor": 1, "moderate": 2, "severe": 4}
        }
        
        hours = base_hours.get(defect_type, {}).get(severity, 3)
        
        return {
            "diagnostic": 0.5,
            "repair": hours,
            "cleanup": 0.5,
            "total": hours + 1
        }
    
    def _get_urgency_level(self, defect_type: str, severity: str) -> Dict[str, Any]:
        """Determine repair urgency"""
        if severity == "severe":
            return {"level": "URGENT", "timeframe": "Within 24-48 hours", "risk": "High"}
        elif severity == "moderate":
            return {"level": "PRIORITY", "timeframe": "Within 1-2 weeks", "risk": "Medium"}
        else:
            return {"level": "ROUTINE", "timeframe": "Within 1-3 months", "risk": "Low"}
    
    def _estimate_timeline(self, repairs: List[Dict]) -> Dict[str, Any]:
        """Estimate project timeline"""
        total_hours = sum(repair.get('labor_hours', {}).get('total', 3) for repair in repairs)
        
        if total_hours <= 8:
            return {"duration": "1 day", "scheduling": "Same day possible"}
        elif total_hours <= 16:
            return {"duration": "2 days", "scheduling": "Schedule 2-3 days out"}
        else:
            return {"duration": "3-5 days", "scheduling": "Major project - plan ahead"}
    
    def _get_professional_recommendations(self, defects: List[Dict]) -> List[str]:
        """Professional recommendations for plumbers"""
        recommendations = []
        
        # Check for patterns
        water_defects = [d for d in defects if 'water' in d.get('type', '')]
        if len(water_defects) > 1:
            recommendations.append("Multiple water-related issues detected - check main water line integrity")
        
        # Check locations
        corner_defects = [d for d in defects if 'corner' in str(d.get('structural_context', {}))]
        if corner_defects:
            recommendations.append("Corner defects often indicate foundation or structural issues - inspect thoroughly")
        
        # General recommendations
        recommendations.extend([
            "Document all work with before/after photos for warranty purposes",
            "Test water pressure and flow rates after repairs",
            "Recommend annual inspection to prevent future issues",
            "Consider upgrading to modern materials for long-term reliability"
        ])
        
        return recommendations
    
    def generate_work_order(self, analysis_data: Dict, customer_info: Dict = None) -> Dict[str, Any]:
        """Generate professional work order"""
        estimate = self.estimate_repair_cost(analysis_data.get('detection', {}).get('defects', []))
        
        work_order = {
            "work_order_number": f"WO-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            "date_created": datetime.now().isoformat(),
            "customer_info": customer_info or {"name": "Customer", "address": "TBD"},
            "inspection_summary": {
                "total_defects": len(analysis_data.get('detection', {}).get('defects', [])),
                "severity_breakdown": self._get_severity_breakdown(analysis_data.get('detection', {}).get('defects', [])),
                "primary_concerns": self._get_primary_concerns(analysis_data.get('detection', {}).get('defects', []))
            },
            "cost_estimate": estimate,
            "next_steps": [
                "Schedule on-site inspection to confirm analysis",
                "Obtain necessary permits if required",
                "Order materials based on confirmed scope",
                "Schedule repair work with customer",
                "Complete repairs and final inspection"
            ],
            "warranty_info": "All repairs covered by 1-year warranty on workmanship, manufacturer warranty on materials"
        }
        
        return work_order
    
    def _get_severity_breakdown(self, defects: List[Dict]) -> Dict[str, int]:
        """Get count of defects by severity"""
        breakdown = {"minor": 0, "moderate": 0, "severe": 0}
        for defect in defects:
            severity = defect.get('severity', 'moderate')
            if severity in breakdown:
                breakdown[severity] += 1
        return breakdown
    
    def _get_primary_concerns(self, defects: List[Dict]) -> List[str]:
        """Identify primary concerns for plumber attention"""
        concerns = []
        
        severe_defects = [d for d in defects if d.get('severity') == 'severe']
        if severe_defects:
            concerns.append(f"{len(severe_defects)} severe defect(s) requiring immediate attention")
        
        water_issues = [d for d in defects if 'water' in d.get('type', '')]
        if water_issues:
            concerns.append("Active water damage detected - source identification critical")
        
        if not concerns:
            concerns.append("Routine maintenance issues - preventive repair recommended")
        
        return concerns
