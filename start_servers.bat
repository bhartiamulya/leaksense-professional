@echo off
echo Starting LeakSense Application...
echo.

echo Starting Backend Server...
start "LeakSense Backend" cmd /k "cd /d backend && .\venv\Scripts\activate && python main.py"

echo Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo Starting Frontend Server...
start "LeakSense Frontend" cmd /k "cd /d frontend && npm run dev"

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause > nul
