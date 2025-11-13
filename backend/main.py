from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import uvicorn
import os
from pathlib import Path
import json
from datetime import datetime

from detection import DefectDetector
from reasoning import DiagnosticEngine
from blueprint import BlueprintGenerator
from report import ReportGenerator
from plumber_tools import PlumberToolkit

app = FastAPI(title="LeakSense API", description="Structural Leak & Crack Diagnosis Tool")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


detector = DefectDetector()
diagnostic_engine = DiagnosticEngine()
blueprint_generator = BlueprintGenerator()
report_generator = ReportGenerator()
plumber_toolkit = PlumberToolkit()


os.makedirs("uploads", exist_ok=True)
os.makedirs("reports", exist_ok=True)

@app.get("/")
async def root():
    return {"message": "LeakSense API is running"}

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    """Analyze uploaded image for defects"""
    try:
        
        file_path = f"uploads/{file.filename}"
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        
        detection_result = detector.detect_defects(file_path)
        
       
        diagnosis = diagnostic_engine.diagnose(detection_result)
        
        
        blueprint_data = blueprint_generator.generate_overlay(detection_result)
        
       
        cost_estimate = plumber_toolkit.estimate_repair_cost(detection_result.get("defects", []))
        
        result = {
            "detection": detection_result,
            "diagnosis": diagnosis,
            "blueprint": blueprint_data,
            "cost_estimate": cost_estimate,
            "timestamp": datetime.now().isoformat(),
            "image_path": file_path
        }
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-report")
async def generate_report(analysis_data: dict):
    """Generate PDF report from analysis data"""
    try:
        print(f"Generating report with data: {analysis_data}")
        report_path = report_generator.generate_pdf_report(analysis_data)
        print(f"Report generated successfully: {report_path}")
        return {"report_path": report_path}
    except Exception as e:
        print(f"Report generation error: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Report generation failed: {str(e)}")

@app.get("/download-report/{report_name}")
async def download_report(report_name: str):
    """Download generated report"""
    report_path = f"reports/{report_name}"
    if os.path.exists(report_path):
        return FileResponse(report_path, media_type='application/pdf', filename=report_name)
    else:
        raise HTTPException(status_code=404, detail="Report not found")

@app.get("/reports")
async def get_reports():
    """Get list of generated reports"""
    try:
        reports_dir = "reports"
        if not os.path.exists(reports_dir):
            return {"reports": []}
        
        reports = []
        for filename in os.listdir(reports_dir):
            if filename.endswith('.pdf'):
                file_path = os.path.join(reports_dir, filename)
                file_stat = os.stat(file_path)
                
                # Extract timestamp from filename if possible
                try:
                    timestamp_part = filename.replace('leaksense_report_', '').replace('.pdf', '')
                    date_part = timestamp_part[:8]  # YYYYMMDD
                    time_part = timestamp_part[9:]  # HHMMSS
                    
                    date_formatted = f"{date_part[:4]}-{date_part[4:6]}-{date_part[6:8]}"
                    time_formatted = f"{time_part[:2]}:{time_part[2:4]}:{time_part[4:6]}"
                except:
                    date_formatted = datetime.fromtimestamp(file_stat.st_mtime).strftime("%Y-%m-%d")
                    time_formatted = datetime.fromtimestamp(file_stat.st_mtime).strftime("%H:%M:%S")
                
                reports.append({
                    "filename": filename,
                    "date": date_formatted,
                    "time": time_formatted,
                    "size": file_stat.st_size,
                    "created": datetime.fromtimestamp(file_stat.st_mtime).isoformat()
                })
        
        
        reports.sort(key=lambda x: x["created"], reverse=True)
        
        return {"reports": reports}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-work-order")
async def generate_work_order(request_data: dict):
    """Generate professional work order for plumbers"""
    try:
        analysis_data = request_data.get("analysis_data", {})
        customer_info = request_data.get("customer_info", {})
        
        work_order = plumber_toolkit.generate_work_order(analysis_data, customer_info)
        return work_order
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Work order generation failed: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
