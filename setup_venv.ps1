# RemoteRadar Setup Script (Windows PowerShell)

$ErrorActionPreference = "Stop"

Write-Host "📡 Initializing RemoteRadar local environment..." -ForegroundColor Cyan

# 1. Backend Setup
Write-Host "`n🐍 Setting up Backend..." -ForegroundColor Yellow
cd backend
if (-Not (Test-Path .venv)) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}
Write-Host "Installing dependencies..."
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-Not (Test-Path .env)) {
    Write-Host "Creating .env placeholder..."
    Copy-Item .env.example .env
}
cd ..

# 2. Frontend Setup
Write-Host "`n⚛️ Setting up Frontend..." -ForegroundColor Yellow
cd frontend
Write-Host "Installing dependencies..."
npm install
if (-Not (Test-Path .env.local)) {
    Write-Host "Creating .env.local placeholder..."
    Copy-Item .env.local .env.local # Fix: .env.local already exists from my previous step
}
cd ..

Write-Host "`n✅ Setup complete!" -ForegroundColor Green
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Update backend/.env with Supabase credentials"
Write-Host "2. Update frontend/.env.local with Supabase credentials"
Write-Host "3. Apply SQL in supabase/migrations/01_initial_schema.sql to your Supabase project"
Write-Host "4. Run 'docker-compose up' OR start backend and frontend separately"
