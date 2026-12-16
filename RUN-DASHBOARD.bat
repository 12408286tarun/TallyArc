@echo off
cd /d "%~dp0"
where npm >nul 2>&1 || (echo Install Node.js LTS first. & pause & exit /b 1)
python -m pip install -r backend\requirements.txt || (pause & exit /b 1)
cd frontend
call npm install || (pause & exit /b 1)
cd ..
start "Commerce AI - Python API" cmd /k "python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000"
cd frontend
start "Commerce AI - React" cmd /k "npm run dev"
timeout /t 5 /nobreak >nul
start http://127.0.0.1:5173
