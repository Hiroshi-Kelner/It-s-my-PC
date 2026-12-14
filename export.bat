@echo off
cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" call ".venv\Scripts\activate.bat"

where pyinstaller >nul 2>nul
if errorlevel 1 (
    echo PyInstaller was not found. Install it in the project environment or add it to PATH.
    goto :error
)

pyinstaller --clean --noconfirm --onedir --noconsole --icon "%CD%\icon.ico" --add-data "%CD%\icon.ico;." "%CD%\main.py"
if errorlevel 1 goto :error

echo Export completed successfully.
pause
exit /b 0

:error
echo Export failed. The previous build may still be in the dist folder.
pause
exit /b 1