# LeakSense Professional

A diagnostic platform for detecting ceiling and wall defects (cracks, water stains, dampness) with automated technical blueprint generation, Indian market cost estimation, and professional repair documentation.

## What It Actually Does

- **Computer Vision Detection** - Uses OpenCV and statistical analysis to detect structural defects in uploaded images
- **Indian Market Pricing** - Realistic cost estimates (₹800-₹25,000) based on actual Indian construction rates
- **Technical Blueprints** - Generates professional engineering-style drawings with defect locations
- **PDF Reports** - Creates comprehensive repair documentation for client use
- **Work Orders** - Professional documentation with material lists and labor estimates

## Technology Stack

### Backend
- **FastAPI** - Python web framework for API endpoints
- **OpenCV** - Image processing and edge/line detection
- **scikit-learn** - KMeans clustering for defect analysis
- **Matplotlib** - Technical blueprint image generation
- **ReportLab** - PDF report creation
- **File Storage** - Local file system for reports and uploads
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - User interface framework
- **Vite** - Development server and build tool
- **TailwindCSS** - CSS styling framework
- **React Query** - API state management
- **Lucide React** - SVG icons

## How It Works

1. **Image Upload** - User uploads ceiling/wall photos through React interface
2. **Computer Vision Analysis** - OpenCV detects edges, lines, corners using Canny edge detection and Hough transforms
3. **Defect Classification** - Rule-based system with statistical analysis classifies cracks, water stains, damp patches, paint bubbles
4. **Cost Calculation** - Indian market rates applied (materials ₹50-₹450, labor ₹200-₹600/hour)
5. **Blueprint Generation** - Matplotlib creates technical drawings with defect coordinates
6. **Report Creation** - ReportLab generates professional PDF with findings and estimates

## API Endpoints

- `POST /analyze` - Process uploaded images and return defect analysis
- `POST /generate-report` - Create PDF reports from analysis results
- `GET /download-report/{report_name}` - Download generated PDF files
- `GET /reports` - List all stored reports
- `POST /generate-work-order` - Generate work orders with cost breakdowns
- `GET /health` - Server status check
