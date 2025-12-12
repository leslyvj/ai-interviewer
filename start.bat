@echo off
echo Starting AI Interviewer Application...
echo =====================================

echo Starting Frontend (Next.js)...
start "Frontend" cmd /k "cd /d C:\Users\ragna\OneDrive\Desktop\ai-interviewer && npm run dev"

echo Waiting 10 seconds for frontend to initialize...
timeout /t 10 /nobreak >nul

echo Starting Backend (Python AI Agent)...
start "Backend" cmd /k "cd /d C:\Users\ragna\OneDrive\Desktop\ai-interviewer && python bot.py dev"

echo =====================================
echo Application should now be running!
echo Frontend: http://localhost:3001
start "" "http://localhost:3001"
