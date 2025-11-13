import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon
import numpy as np
import io
import base64
from datetime import datetime
from typing import Dict, List, Any

class TechnicalBlueprintGenerator:
    def __init__(self):
        self.blueprint_width = 1000
        self.blueprint_height = 800
        
    def create_technical_blueprint(self, defects: List[Dict[str, Any]], structural_analysis: Dict[str, Any] = None) -> str:
        """Create professional technical blueprint like engineering drawings"""
        
        fig, ax = plt.subplots(1, 1, figsize=(16, 12))
        ax.set_xlim(0, self.blueprint_width)
        ax.set_ylim(0, self.blueprint_height)
        ax.set_aspect('equal')
        
        ax.set_facecolor('white')
        fig.patch.set_facecolor('white')
    
        self._draw_technical_grid(ax)
        
        self._draw_building_structure(ax, structural_analysis)
        
        
        if structural_analysis and structural_analysis.get('image_type') in ['ceiling', 'corner']:
            self._draw_plumbing_system(ax)
        
        
        self._mark_defect_locations_professional(ax, defects, structural_analysis)
        
        
        self._add_technical_annotations(ax)
        
        
        self._apply_technical_styling(ax)
        
        
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=300, bbox_inches='tight', 
                   facecolor='white', edgecolor='none')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        plt.close()
        
        return image_base64
    
    def _draw_technical_grid(self, ax):
        """Draw technical blueprint grid"""
        # Major grid lines
        major_spacing = 50
        for x in range(0, self.blueprint_width + 1, major_spacing):
            ax.axvline(x, color='#E0E0E0', linewidth=0.8, alpha=0.7)
        for y in range(0, self.blueprint_height + 1, major_spacing):
            ax.axhline(y, color='#E0E0E0', linewidth=0.8, alpha=0.7)
        
        minor_spacing = 10
        for x in range(0, self.blueprint_width + 1, minor_spacing):
            ax.axvline(x, color='#F0F0F0', linewidth=0.3, alpha=0.5)
        for y in range(0, self.blueprint_height + 1, minor_spacing):
            ax.axhline(y, color='#F0F0F0', linewidth=0.3, alpha=0.5)
    
    def _draw_building_structure(self, ax, structural_analysis: Dict[str, Any] = None):
        """Draw room walls and structure like technical drawings"""
       
        wall_thickness = 4
        
       
        walls = [
            
            [(100, 100), (900, 100)], 
            [(900, 100), (900, 700)],  
            [(900, 700), (100, 700)], 
            [(100, 700), (100, 100)],  
            
           
            [(300, 100), (300, 400)], 
            [(100, 400), (700, 400)],  
        ]
        
        for wall in walls:
            start, end = wall
            ax.plot([start[0], end[0]], [start[1], end[1]], 
                   'k-', linewidth=wall_thickness, solid_capstyle='butt')
        
        
        self._draw_door(ax, 450, 100, 80)  
        self._draw_window(ax, 100, 550, 60) 
        
       
        self._draw_beam(ax, 200, 650, 500, 20)  
        self._draw_column(ax, 500, 250, 30)    
    
    def _draw_plumbing_system(self, ax):
        """Draw plumbing system like professional diagrams"""
       
        supply_color = '#0066CC'
        drain_color = '#CC0000'
        
        
        ax.plot([150, 850], [150, 150], color=supply_color, linewidth=3, label='Water Supply')
        
       
        branches = [
            ([200, 200], [200, 350]),  
            ([400, 400], [400, 150]),  
            ([600, 600], [600, 350]),  
        ]
        
        for branch in branches:
            start, end = branch
            ax.plot([start[0], end[0]], [start[1], end[1]], 
                   color=supply_color, linewidth=2, linestyle='-')
        
        
        ax.plot([180, 820], [130, 130], color=drain_color, linewidth=3, label='Drainage')
        
        
        self._draw_fixture(ax, 200, 350, 'SINK')
        self._draw_fixture(ax, 400, 150, 'WH')  
        self._draw_fixture(ax, 600, 350, 'TOILET')
        
        
        self._draw_valve(ax, 250, 150)
        self._draw_valve(ax, 550, 150)
        
        
        joint_positions = [(200, 150), (400, 150), (600, 150)]
        for pos in joint_positions:
            circle = Circle(pos, 8, facecolor=supply_color, edgecolor='black', linewidth=1)
            ax.add_patch(circle)
    
    def _draw_electrical_system(self, ax):
        """Draw electrical system"""
        electrical_color = '#FF6600'
        
       
        ax.plot([120, 880], [680, 680], color=electrical_color, linewidth=2, 
               linestyle='--', alpha=0.7, label='Electrical')
        
       
        outlet_positions = [(200, 120), (500, 120), (800, 120)]
        for pos in outlet_positions:
            rect = Rectangle((pos[0]-10, pos[1]-5), 20, 10, 
                           facecolor='white', edgecolor=electrical_color, linewidth=2)
            ax.add_patch(rect)
            ax.text(pos[0], pos[1], 'O', ha='center', va='center', fontsize=8, fontweight='bold')
    
    def _mark_defect_locations_professional(self, ax, defects, structural_analysis: Dict[str, Any] = None):
        """Mark defect locations with professional symbols"""
        defect_colors = {
            'crack': '#FF0000',
            'water_stain': '#FF6600', 
            'damp_patch': '#0066FF',
            'paint_bubble': '#00AA00'
        }
        
        defect_labels = {
            'crack': 'C',
            'water_stain': 'W',
            'damp_patch': 'D',
            'paint_bubble': 'P'
        }
        
        for i, defect in enumerate(defects):
            
            if structural_analysis and 'dimensions' in structural_analysis:
                
                img_width = structural_analysis['dimensions']['width']
                img_height = structural_analysis['dimensions']['height']
                
               
                defect_x = defect.get('center', [img_width//2, img_height//2])[0]
                defect_y = defect.get('center', [img_width//2, img_height//2])[1]
                
               
                x = 150 + (defect_x / img_width) * 700  # Map to blueprint width
                y = 150 + (defect_y / img_height) * 500  # Map to blueprint height
            else:
               
                x = 200 + (i * 150) % 600
                y = 200 + (i * 100) % 400
            
            color = defect_colors.get(defect.get('type', 'unknown'), '#666666')
            label = defect_labels.get(defect.get('type', 'unknown'), 'X')
            
            
            square = Rectangle((x-20, y-20), 40, 40, facecolor='white', 
                             edgecolor=color, linewidth=3)
            ax.add_patch(square)
            
           
            ax.text(x, y, label, ha='center', va='center', 
                   fontsize=16, fontweight='bold', color=color)
            
            
            ax.text(x, y-35, f'D{i+1}', ha='center', va='center', 
                   fontsize=10, fontweight='bold', color='black')
            
           
            context_info = ""
            if 'structural_context' in defect:
                context = defect['structural_context']
                context_info = f" ({context.get('region', 'unknown region')})"
            
           
            ax.annotate(f'DEFECT D{i+1}: {defect.get("type", "UNKNOWN").replace("_", " ").upper()}{context_info}',
                       xy=(x, y), xytext=(x+80, y+60),
                       arrowprops=dict(arrowstyle='->', color='black', lw=1.5),
                       bbox=dict(boxstyle="round,pad=0.5", facecolor='white', 
                               edgecolor='black', linewidth=1),
                       fontsize=8, fontweight='normal')
    
    def _draw_door(self, ax, x, y, width):
        """Draw door symbol"""
        ax.plot([x, x+width], [y, y], 'k-', linewidth=2)
        arc = patches.Arc((x, y), width*1.5, width*1.5, angle=0, 
                         theta1=0, theta2=90, color='black', linewidth=1)
        ax.add_patch(arc)
        ax.text(x+width/2, y-20, 'DOOR', ha='center', fontsize=8, fontweight='bold')
    
    def _draw_window(self, ax, x, y, height):
        """Draw window symbol"""
        rect = Rectangle((x-5, y), 10, height, facecolor='white', 
                        edgecolor='black', linewidth=2)
        ax.add_patch(rect)
        ax.plot([x, x], [y+height/3, y+2*height/3], 'k-', linewidth=1)
        ax.text(x-25, y+height/2, 'WINDOW', ha='center', va='center', 
               rotation=90, fontsize=8, fontweight='bold')
    
    def _draw_beam(self, ax, x, y, length, height):
        """Draw structural beam"""
        rect = Rectangle((x, y-height/2), length, height, 
                        facecolor='#CCCCCC', edgecolor='black', linewidth=2,
                        hatch='///')
        ax.add_patch(rect)
        ax.text(x+length/2, y, 'BEAM', ha='center', va='center', 
               fontsize=8, fontweight='bold')
    
    def _draw_column(self, ax, x, y, size):
        """Draw structural column"""
        rect = Rectangle((x-size/2, y-size/2), size, size, 
                        facecolor='#AAAAAA', edgecolor='black', linewidth=2,
                        hatch='xxx')
        ax.add_patch(rect)
        ax.text(x, y-size-15, 'COL', ha='center', fontsize=8, fontweight='bold')
    
    def _draw_fixture(self, ax, x, y, label):
        """Draw plumbing fixture"""
        if label == 'SINK':
            rect = Rectangle((x-20, y-15), 40, 30, facecolor='lightblue', 
                           edgecolor='black', linewidth=2)
            ax.add_patch(rect)
        elif label == 'WH':
            circle = Circle((x, y), 25, facecolor='lightcoral', 
                          edgecolor='black', linewidth=2)
            ax.add_patch(circle)
        elif label == 'TOILET':
            ellipse = patches.Ellipse((x, y), 30, 40, facecolor='white', 
                                    edgecolor='black', linewidth=2)
            ax.add_patch(ellipse)
        
        ax.text(x, y-40, label, ha='center', fontsize=8, fontweight='bold')
    
    def _draw_valve(self, ax, x, y):
        """Draw valve symbol"""
        diamond = patches.RegularPolygon((x, y), 4, radius=12, 
                                       facecolor='yellow', edgecolor='black', linewidth=2)
        ax.add_patch(diamond)
        ax.text(x, y-20, 'VALVE', ha='center', fontsize=7, fontweight='bold')
    
    def _add_technical_annotations(self, ax):
        """Add technical annotations and dimensions"""
        title_box = Rectangle((750, 50), 200, 100, facecolor='white', 
                            edgecolor='black', linewidth=2)
        ax.add_patch(title_box)
        
        ax.text(850, 120, 'LEAKSENSE ANALYSIS', ha='center', va='center',
               fontsize=12, fontweight='bold')
        ax.text(850, 100, 'STRUCTURAL DEFECT PLAN', ha='center', va='center',
               fontsize=10)
        ax.text(850, 80, f'DATE: {datetime.now().strftime("%Y-%m-%d")}', 
               ha='center', va='center', fontsize=8)
        ax.text(850, 65, 'SCALE: 1:100', ha='center', va='center', fontsize=8)
        ax.annotate('N', xy=(50, 750), xytext=(50, 770),
                   arrowprops=dict(arrowstyle='->', lw=3, color='black'),
                   fontsize=16, fontweight='bold', ha='center')
    
    def _apply_technical_styling(self, ax):
        """Apply technical drawing styling"""
        ax.set_xticks([])
        ax.set_yticks([])
        
       
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_linewidth(2)
            spine.set_color('black')
        
        
        legend_elements = [
            plt.Line2D([0], [0], color='#0066CC', lw=3, label='Water Supply'),
            plt.Line2D([0], [0], color='#CC0000', lw=3, label='Drainage'),
            plt.Line2D([0], [0], color='#FF6600', lw=2, linestyle='--', label='Electrical'),
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#FF0000', 
                      markersize=10, label='Defect Location')
        ]
        
        ax.legend(handles=legend_elements, loc='upper left', 
                 bbox_to_anchor=(0.02, 0.98), frameon=True, 
                 fancybox=True, shadow=True)
