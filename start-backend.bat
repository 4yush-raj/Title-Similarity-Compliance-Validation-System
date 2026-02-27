@echo off
REM PRGI Title Verification - Backend Startup Script (Windows CMD)

echo.
echo ================================================
echo   PRGI Title Verification Backend
echo ================================================
echo.

REM Navigate to backend directory
cd /d "%~dp0backend"

echo Backend directory: %cd%
echo.
echo Starting uvicorn server on http://127.0.0.1:8000
echo Press Ctrl+C to stop the server
echo.

REM Run uvicorn with the FastAPI app
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000

pause
