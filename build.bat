@echo off
chcp 65001 >nul
title Sanyly — EXE Builder
cd /d "%~dp0"

echo ========================================
echo           SANYLY BUILD
echo ========================================
echo.

where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python was not found.
    echo Install Python 3 from https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo.
echo [1/3] Checking build dependencies...
python -m pip install --upgrade pip
if errorlevel 1 goto :error
python -m pip install pyinstaller "qrcode[pil]"
if errorlevel 1 goto :error

echo.
echo [2/3] Cleaning old build output...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist RestartProject.spec del /q RestartProject.spec

echo.
echo [3/3] Building one-file EXE...
python -m PyInstaller --noconfirm --clean --onefile --windowed --name RestartProject restart.py
if errorlevel 1 goto :error

echo.
echo ========================================
echo BUILD SUCCESS
echo File: dist\RestartProject.exe
echo ========================================
pause
exit /b 0

:error
echo.
echo [ERROR] Build failed. Read the messages above.
pause
exit /b 1
