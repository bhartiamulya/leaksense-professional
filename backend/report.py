from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os
import base64
import io
from PIL import Image as PILImage
from typing import Dict, Any, List

class ReportGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
        
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        ))
        
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=16,
            spaceAfter=12,
            spaceBefore=20,
            textColor=colors.darkblue,
            borderWidth=1,
            borderColor=colors.darkblue,
            borderPadding=5
        ))
        
        self.styles.add(ParagraphStyle(
            name='DefectItem',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=8,
            leftIndent=20,
            bulletIndent=10
        ))
        
        self.styles.add(ParagraphStyle(
            name='Recommendation',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=6,
            leftIndent=15,
            textColor=colors.darkgreen
        ))
    
    def generate_pdf_report(self, analysis_data: Dict[str, Any]) -> str:
        """Generate comprehensive PDF report"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"leaksense_report_{timestamp}.pdf"
        report_path = f"reports/{report_filename}"
        
        # Ensure reports directory exists
        os.makedirs("reports", exist_ok=True)
        
        # Create PDF document
        doc = SimpleDocTemplate(report_path, pagesize=A4, topMargin=1*inch)
        story = []
        
        # Add content sections
        story.extend(self._create_title_section(analysis_data))
        story.extend(self._create_executive_summary(analysis_data))
        story.extend(self._create_detection_results(analysis_data))
        story.extend(self._create_diagnosis_section(analysis_data))
        story.extend(self._create_blueprint_section(analysis_data))
        story.extend(self._create_recommendations_section(analysis_data))
        story.extend(self._create_appendix_section(analysis_data))
        
        # Build PDF
        doc.build(story)
        
        return report_filename
    
    def _create_title_section(self, analysis_data: Dict[str, Any]) -> List:
        """Create title page section"""
        story = []
        
        # Main title
        title = Paragraph("LeakSense Structural Analysis Report", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 0.5*inch))
        
        # Report metadata table
        report_data = [
            ['Report Generated:', datetime.now().strftime("%B %d, %Y at %I:%M %p")],
            ['Analysis Type:', 'Structural Defect Detection'],
            ['Total Defects Found:', str(analysis_data.get('detection', {}).get('total_defects', 0))],
            ['Overall Severity:', analysis_data.get('diagnosis', {}).get('severity', 'Unknown').title()],
            ['Priority Level:', analysis_data.get('diagnosis', {}).get('priority', 'Unknown').title()]
        ]
        
        metadata_table = Table(report_data, colWidths=[2.5*inch, 3*inch])
        metadata_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        
        story.append(metadata_table)
        story.append(PageBreak())
        
        return story
    
    def _create_executive_summary(self, analysis_data: Dict[str, Any]) -> List:
        """Create executive summary section"""
        story = []
        
        story.append(Paragraph("Executive Summary", self.styles['SectionHeader']))
        
        diagnosis = analysis_data.get('diagnosis', {})
        detection = analysis_data.get('detection', {})
        
        # Overall assessment
        assessment = diagnosis.get('overall_assessment', 'No assessment available.')
        story.append(Paragraph(assessment, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Key findings
        story.append(Paragraph("Key Findings:", self.styles['Heading3']))
        
        findings = []
        if detection.get('total_defects', 0) > 0:
            findings.append(f"• {detection['total_defects']} structural defects identified")
            
            defect_types = {}
            for defect in detection.get('defects', []):
                defect_type = defect['type'].replace('_', ' ').title()
                defect_types[defect_type] = defect_types.get(defect_type, 0) + 1
            
            for defect_type, count in defect_types.items():
                findings.append(f"• {count} {defect_type}{'s' if count > 1 else ''} detected")
        else:
            findings.append("• No structural defects detected")
        
        findings.append(f"• Overall severity level: {diagnosis.get('severity', 'Unknown').title()}")
        findings.append(f"• Recommended priority: {diagnosis.get('priority', 'Unknown').title()}")
        
        for finding in findings:
            story.append(Paragraph(finding, self.styles['DefectItem']))
        
        story.append(Spacer(1, 20))
        
        return story
    
    def _create_detection_results(self, analysis_data: Dict[str, Any]) -> List:
        """Create detection results section"""
        story = []
        
        story.append(Paragraph("Detection Results", self.styles['SectionHeader']))
        
        detection = analysis_data.get('detection', {})
        defects = detection.get('defects', [])
        
        if not defects:
            story.append(Paragraph("No structural defects were detected in the analyzed image.", 
                                 self.styles['Normal']))
            return story
        
        table_data = [['Defect Type', 'Confidence', 'Severity', 'Location', 'Area (px²)']]
        
        for defect in defects:
            defect_type = defect['type'].replace('_', ' ').title()
            confidence = f"{defect['confidence']:.1%}"
            severity = defect['severity'].title()
            location = f"({defect['center'][0]}, {defect['center'][1]})"
            area = f"{defect.get('area', 0):.0f}"
            
            table_data.append([defect_type, confidence, severity, location, area])
        
        defects_table = Table(table_data, colWidths=[1.5*inch, 1*inch, 1*inch, 1.2*inch, 1*inch])
        defects_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))
        
        story.append(defects_table)
        story.append(Spacer(1, 20))
        
        annotated_image_path = detection.get('annotated_image_path')
        if annotated_image_path and os.path.exists(annotated_image_path):
            story.append(Paragraph("Annotated Analysis Image", self.styles['Heading3']))
            
            try:
                # Resize image to fit page
                img = Image(annotated_image_path, width=5*inch, height=3.75*inch)
                story.append(img)
                story.append(Spacer(1, 12))
            except Exception as e:
                story.append(Paragraph(f"Could not load annotated image: {str(e)}", 
                                     self.styles['Normal']))
        
        return story
    
    def _create_diagnosis_section(self, analysis_data: Dict[str, Any]) -> List:
        """Create diagnosis section"""
        story = []
        
        story.append(Paragraph("Diagnostic Analysis", self.styles['SectionHeader']))
        
        diagnosis = analysis_data.get('diagnosis', {})
        
       
        story.append(Paragraph("Probable Causes:", self.styles['Heading3']))
        causes = diagnosis.get('probable_causes', ['No specific causes identified'])
        for cause in causes:
            story.append(Paragraph(f"• {cause}", self.styles['DefectItem']))
        
        story.append(Spacer(1, 15))
        
        
        individual_diagnoses = diagnosis.get('individual_diagnoses', [])
        if individual_diagnoses:
            story.append(Paragraph("Detailed Defect Analysis:", self.styles['Heading3']))
            
            for i, defect_diagnosis in enumerate(individual_diagnoses, 1):
                story.append(Paragraph(f"Defect {i}: {defect_diagnosis['defect_type'].replace('_', ' ').title()}", 
                                     self.styles['Heading4']))
                
                details = [
                    f"Location: {defect_diagnosis['location'].replace('_', ' ').title()}",
                    f"Severity: {defect_diagnosis['severity'].title()}",
                    f"Confidence: {defect_diagnosis['confidence']:.1%}",
                    f"Urgency: {defect_diagnosis['urgency'].title()}"
                ]
                
                for detail in details:
                    story.append(Paragraph(f"• {detail}", self.styles['DefectItem']))
                
                story.append(Spacer(1, 10))
        
        return story
    
    def _create_blueprint_section(self, analysis_data: Dict[str, Any]) -> List:
        """Create blueprint visualization section"""
        story = []
        
        story.append(Paragraph("Blueprint Analysis", self.styles['SectionHeader']))
        
        blueprint_data = analysis_data.get('blueprint', {})
        
        blueprint_image = blueprint_data.get('blueprint_image')
        if blueprint_image:
            story.append(Paragraph("Structural Layout with Defect Locations", self.styles['Heading3']))
            
            try:
                
                image_data = base64.b64decode(blueprint_image)
                image_buffer = io.BytesIO(image_data)
                
              
                temp_image_path = "temp_blueprint.png"
                with open(temp_image_path, 'wb') as f:
                    f.write(image_data)
                
               
                img = Image(temp_image_path, width=6*inch, height=4.5*inch)
                story.append(img)
                story.append(Spacer(1, 12))
                
                
                if os.path.exists(temp_image_path):
                    os.remove(temp_image_path)
                    
            except Exception as e:
                story.append(Paragraph(f"Could not load blueprint image: {str(e)}", 
                                     self.styles['Normal']))
        
        
        defect_zones = blueprint_data.get('defect_zones', [])
        if defect_zones:
            story.append(Paragraph("High-Risk Zones Identified:", self.styles['Heading3']))
            
            for zone in defect_zones:
                zone_info = f"Zone {zone['id']}: {zone['risk_level'].replace('_', ' ').title()} " \
                           f"({zone['defect_count']} defects)"
                story.append(Paragraph(f"• {zone_info}", self.styles['DefectItem']))
        
        return story
    
    def _create_recommendations_section(self, analysis_data: Dict[str, Any]) -> List:
        """Create recommendations section"""
        story = []
        
        story.append(Paragraph("Repair Recommendations", self.styles['SectionHeader']))
        
        diagnosis = analysis_data.get('diagnosis', {})
        blueprint_data = analysis_data.get('blueprint', {})
        
        
        repair_suggestions = diagnosis.get('repair_suggestions', [])
        if repair_suggestions:
            story.append(Paragraph("General Recommendations:", self.styles['Heading3']))
            for suggestion in repair_suggestions:
                story.append(Paragraph(f"• {suggestion}", self.styles['Recommendation']))
            
            story.append(Spacer(1, 15))
       
        spatial_recommendations = blueprint_data.get('recommendations', [])
        if spatial_recommendations:
            story.append(Paragraph("Location-Specific Recommendations:", self.styles['Heading3']))
            for rec in spatial_recommendations:
                priority_color = colors.red if rec['priority'] == 'high' else colors.orange if rec['priority'] == 'medium' else colors.green
                
                rec_style = ParagraphStyle(
                    name='PriorityRec',
                    parent=self.styles['Recommendation'],
                    textColor=priority_color
                )
                
                story.append(Paragraph(f"• [{rec['priority'].upper()}] {rec['message']}", rec_style))
            
            story.append(Spacer(1, 15))
        
       
        priority = diagnosis.get('priority', 'low')
        story.append(Paragraph("Recommended Action Timeline:", self.styles['Heading3']))
        
        timeline_text = {
            'high': "Immediate action required (within 1-2 weeks). Address severe defects first.",
            'medium': "Action recommended within 1-3 months. Monitor condition regularly.",
            'low': "Address during next maintenance cycle (3-6 months). Continue monitoring."
        }
        
        story.append(Paragraph(timeline_text.get(priority, "Consult professional for timeline."), 
                             self.styles['Normal']))
        
        return story
    
    def _create_appendix_section(self, analysis_data: Dict[str, Any]) -> List:
        """Create appendix section"""
        story = []
        
        story.append(PageBreak())
        story.append(Paragraph("Appendix", self.styles['SectionHeader']))
        
        # Technical details
        story.append(Paragraph("Technical Analysis Details", self.styles['Heading3']))
        
        detection = analysis_data.get('detection', {})
        diagnosis = analysis_data.get('diagnosis', {})
        
        tech_details = [
            f"Analysis Timestamp: {analysis_data.get('timestamp', 'Unknown')}",
            f"Image Dimensions: {detection.get('image_dimensions', {}).get('width', 'Unknown')} x {detection.get('image_dimensions', {}).get('height', 'Unknown')} pixels",
            f"Detection Confidence: {diagnosis.get('confidence', 0):.1%}",
            f"Total Processing Time: < 30 seconds",
            f"Analysis Method: Computer Vision + Rule-based Reasoning"
        ]
        
        for detail in tech_details:
            story.append(Paragraph(f"• {detail}", self.styles['Normal']))
        
        story.append(Spacer(1, 20))
        
        
        story.append(Paragraph("Disclaimer", self.styles['Heading3']))
        disclaimer_text = """
        This automated analysis is provided as a preliminary assessment tool. While LeakSense uses 
        advanced computer vision and diagnostic algorithms, this report should not replace professional 
        structural inspection by qualified engineers or contractors. For severe defects or structural 
        concerns, always consult with licensed professionals. The accuracy of detection depends on 
        image quality, lighting conditions, and visibility of defects.
        """
        story.append(Paragraph(disclaimer_text, self.styles['Normal']))
        
        story.append(Spacer(1, 20))
        story.append(Paragraph("Support Information", self.styles['Heading3']))
        story.append(Paragraph("For questions about this report or LeakSense analysis:", self.styles['Normal']))
        story.append(Paragraph("• Email: support@leaksense.ai", self.styles['Normal']))
        story.append(Paragraph("• Documentation: https://leaksense.ai/docs", self.styles['Normal']))
        
        return story
