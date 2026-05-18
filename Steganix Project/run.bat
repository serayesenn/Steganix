@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>&1
if errorlevel 1 (
    echo Python bulunamadi. https://www.python.org/downloads/ adresinden Python 3.10+ kurun.
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Sanal ortam olusturuluyor...
    python -m venv .venv
    if errorlevel 1 exit /b 1
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip -q
pip install -r requirements.txt
if errorlevel 1 exit /b 1

echo.
echo Uygulama baslatiliyor: http://localhost:8501
echo Kapatmak icin bu pencerede Ctrl+C kullanin.
echo.
streamlit run app.py
