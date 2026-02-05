@echo off
echo ========================================
echo GPS Mental Health - Quick Fix and Start
echo ========================================
echo.

echo Installing missing dependencies...
pip install --user pytz python-dotenv
echo.

echo Starting backend server...
cd backend
start "Backend Server" cmd /k "echo Backend running on http://localhost:8000 && echo API Docs: http://localhost:8000/docs && echo. && python main.py"

echo.
echo Backend starting...
echo Wait 5 seconds, then the frontend will start...
timeout /t 5 /nobreak >nul

echo.
echo Installing frontend dependencies (first time only)...
cd ..\frontend
if not exist "node_modules\" (
    echo Installing Node modules...
    call npm install
)

echo.
echo Starting frontend...
start "Frontend Server" cmd /k "echo Frontend running on http://localhost:3000 && echo. && npm start"

echo.
echo ========================================
echo Both servers are starting!
echo ========================================
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Check the other windows for startup progress.
echo Your browser should open automatically.
echo.
pause
