@echo off
echo Starting AXL Local AI...
if exist venv\Scripts\activate (
    call venv\Scripts\activate
)
streamlit run main.py
pause
