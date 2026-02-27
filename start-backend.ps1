# PRGI Title Verification - Backend Startup Script
Write-Host "Starting PRGI Title Verification Backend..." -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan

# Navigate to backend directory
Set-Location (Join-Path $PSScriptRoot "backend")

Write-Host "Backend directory: $(Get-Location)" -ForegroundColor Yellow
Write-Host ""
Write-Host "Starting uvicorn server on http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Run uvicorn with the FastAPI app
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000

Write-Host "Server stopped." -ForegroundColor Red
