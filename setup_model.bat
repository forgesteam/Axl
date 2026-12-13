@echo off
echo ==========================================
echo   Pulling Default Local Model (llama3.2)
echo ==========================================
where ollama >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Ollama is not installed or not in PATH.
    echo Download it from https://ollama.com/download
    pause
    exit /b 1
)
ollama pull llama3.2
echo.
echo Model ready! Run start.bat to launch AXL Local AI.
pause
