@echo off
setlocal
cd /d "%~dp0"

echo Installing build requirements...
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
if errorlevel 1 goto error

echo Building Pet Care Simulator executable...
py -m PyInstaller --noconfirm --clean --onefile --windowed --name PetCareSimulator main.py
if errorlevel 1 goto error

echo.
echo Build complete. Your executable is in the dist folder:
echo %CD%\dist\PetCareSimulator.exe
pause
exit /b 0

:error
echo.
echo Build failed. Check the messages above and make sure Python is installed.
pause
exit /b 1
