@echo off
echo ========================================
echo Starting GPS Mental Health Backend
echo ========================================
echo.
cd backend
echo Starting FastAPI server on http://localhost:8001
echo API Documentation: http://localhost:8001/docs
echo.
echo Press Ctrl+C to stop the server
echo.
python main.py
pause
