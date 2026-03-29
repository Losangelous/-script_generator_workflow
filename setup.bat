@echo off
setlocal enabledelayedexpansion
echo ========================================
echo Script Generator Workflow - Auto Setup
echo Requires Python 3.10
echo ========================================
echo.

set PYTHON_CMD=

REM Try to find Python 3.10 specifically
for %%P in (
    "C:\Python310\python.exe"
    "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe"
    "%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    "%PROGRAMFILES%\Python310\python.exe"
    "%PROGRAMFILES(X86)%\Python310\python.exe"
    py -3.10
    python3.10
) do (
    if exist %%P (
        %%P --version 2>nul | findstr "3.10" >nul
        if !errorlevel! equ 0 (
            set PYTHON_CMD=%%P
            echo Found Python 3.10 at: %%P
            goto :found_python
        )
    )
)

REM Check if regular python is 3.10
python --version 2>nul | findstr "3.10" >nul
if !errorlevel! equ 0 (
    set PYTHON_CMD=python
    echo Found Python 3.10 as default: python
    goto :found_python
)

echo.
echo ========================================
echo Python 3.10 NOT FOUND!
echo ========================================
echo.
echo Installing Python 3.10 now...
echo This may take 3-5 minutes...
echo.

REM Try winget first
winget install Python.Python.3.10 --silent --accept-package-agreements --accept-source-agreements
if !errorlevel! equ 0 goto :after_install

REM Try Microsoft Store as backup
start ms-windows-store://search/?query=python+3.10
echo.
echo Microsoft Store opened. Please:
echo 1. Click "Get" on Python 3.10
echo 2. Wait for installation
echo 3. Press any key to continue
echo.
pause

:after_install
echo.
echo Python 3.10 should be installed now.
echo Searching for installation...

REM Search again for Python 3.10
for %%P in (
    "C:\Python310\python.exe"
    "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe"
    "%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    "%PROGRAMFILES%\Python310\python.exe"
    py -3.10
) do (
    if exist %%P (
        %%P --version 2>nul | findstr "3.10" >nul
        if !errorlevel! equ 0 (
            set PYTHON_CMD=%%P
            echo Found Python 3.10 at: %%P
            goto :found_python
        )
    )
)

echo.
echo ERROR: Cannot find Python 3.10 after installation!
echo Please restart command prompt and run again.
echo.
pause
exit /b 1

:found_python
echo.
echo ========================================
echo Installing packages with %PYTHON_CMD%...
echo ========================================
echo.

REM Clear pip cache
%PYTHON_CMD% -m pip cache purge 2>nul

REM Upgrade pip first
%PYTHON_CMD% -m pip install --upgrade pip --user

REM Install main requirements
%PYTHON_CMD% -m pip install -r requirements.txt --user
if !errorlevel! equ 0 goto :setup_success

echo.
echo Standard install failed, trying minimal packages...
%PYTHON_CMD% -m pip install google-genai openai python-dotenv --user
if !errorlevel! equ 0 goto :setup_success

echo.
echo ========================================
echo ERROR: Installation failed!
echo ========================================
echo.
echo Try:
echo 1. Run as Administrator
echo 2. Disable antivirus
echo 3. Check internet connection
echo.
pause
exit /b 1

:setup_success
echo.
echo ========================================
echo Packages installed successfully!
echo ========================================
echo.

REM Setup environment file
if not exist .env (
    if exist .env.example (
        copy .env.example .env >nul
        echo Created .env file from template
        echo.
        echo IMPORTANT: Add your API keys to .env file:
        echo   GEMINI_API_KEY: https://aistudio.google.com/app/apikey
        echo   OPENAI_API_KEY: https://platform.openai.com/api-keys
        echo.
        set /p edit_now="Edit .env now? (y/n): "
        if /i "!edit_now!"=="y" notepad .env
    ) else (
        echo WARNING: .env.example not found
    )
) else (
    echo .env file already exists
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.

REM Create start_gui.bat for launching the GUI
echo @echo off > start_gui.bat
echo %PYTHON_CMD% -m streamlit run app.py >> start_gui.bat
echo pause >> start_gui.bat
echo.
echo Created start_gui.bat - Double-click it to launch the GUI
echo.

REM Create run_cli.bat for command line usage
echo @echo off > run_cli.bat
echo %PYTHON_CMD% main.py %%* >> run_cli.bat
echo.
echo Usage:
echo   GUI:     Double-click start_gui.bat
echo   CLI:     run_cli.bat "Your script prompt"
echo   Direct:  %PYTHON_CMD% -m streamlit run app.py
echo.

set /p launch_now="Launch GUI now? (y/n): "
if /i "!launch_now!==y" (
    echo.
    echo Starting GUI...
    %PYTHON_CMD% -m streamlit run app.py
)

echo.
pause
