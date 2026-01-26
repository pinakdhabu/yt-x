@echo off
REM Windows installation script for YT-X

echo Installing YT-X...
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python not found. Please install Python 3.7+
    pause
    exit /b 1
)

echo [1/4] Checking dependencies...

REM Check yt-dlp
yt-dlp --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing yt-dlp...
    pip install yt-dlp
)

REM Check mpv
mpv --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo Warning: mpv not found.
    echo Please install mpv from: https://mpv.io/installation/
    echo Or install VLC from: https://www.videolan.org/vlc/
)

echo.
echo [2/4] Creating config directory...
if not exist "%USERPROFILE%\.config\yt-x" mkdir "%USERPROFILE%\.config\yt-x"

echo [3/4] Setting up yt-x...
copy yt_x.py "%USERPROFILE%\.config\yt-x\yt_x.py" >nul

echo [4/4] Creating launcher...
echo @echo off > yt-x.bat
echo python "%USERPROFILE%\.config\yt-x\yt_x.py" %%* >> yt-x.bat

echo.
echo ================================================
echo  YT-X Installation Complete!
echo ================================================
echo.
echo To run: yt-x.bat
echo.
echo Optional: Add yt-x.bat to your PATH for global access
echo.
pause
