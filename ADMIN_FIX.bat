@echo off
echo ============================================
echo  FIX: Install Missing Dependencies 
echo  RUN THIS AS ADMINISTRATOR!
echo ============================================
echo.
echo Right-click this file and select "Run as administrator"
echo.
pause

echo Installing pytz...
pip install pytz --force-reinstall
echo.

echo Installing geopy...
pip install geopy
echo.

echo Done! Now try running start_backend.bat
echo.
pause
