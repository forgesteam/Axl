@echo off
echo ==========================================
echo   Installing AXL Local AI Dependencies
echo ==========================================
python -m venv venv
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Installation complete! Run setup_model.bat next.
pause
