@echo off
echo ========================================
echo Installing All Dependencies
echo ========================================
echo.
echo This will take a few minutes...
echo.

echo [1/2] Installing Python dependencies...
pip install -r requirements.txt
echo.
echo Python dependencies installed!
echo.

echo [2/2] Installing Node.js dependencies...
cd frontend
npm install
cd ..
echo.
echo Node.js dependencies installed!
echo.

echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run start_backend.bat
echo 2. Run start_frontend.bat (in a new terminal)
echo 3. Open http://localhost:3000 in your browser
echo.
pause
