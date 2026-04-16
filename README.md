# RemoteRadar 🛰️

A personal AI-powered remote job aggregator and tracker designed for India-based freshers targeting AI/ML, Data Science, and SDE roles.

## 🌟 Features (Planned)
- **Smart Aggregation**: Scrapes RemoteOK, Himalayas, WWR, AIJobs.net, and more.
- **India-Eligibility Filter**: Automatically flags jobs that hire from India.
- **AI Matching**: Scores jobs based on your specific skills using LLMs (NVIDIA NIM).
- **Application Tracker**: Kanban-style tracker for your job search pipeline.
- **Daily Alerts**: Clean email summaries of the best matches.

## 🏗️ Architecture
- **Backend**: FastAPI, SQLAlchemy (Async), PostgreSQL (Supabase)
- **Frontend**: Next.js 14, Tailwind CSS, Radix UI
- **Database**: Supabase
- **AI/ML**: Python NLP + NVIDIA NIM APIs

## 🚀 Quick Start (Phase 0)

### 1. Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- Supabase Account

### 2. Setup Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```
*Note: Update `.env` with your Supabase credentials.*

### 3. Setup Frontend
```bash
cd frontend
npm install
cp .env.local.example .env.local
```
*Note: Update `.env.local` with your Supabase credentials.*

### 4. Database
Apply the initial schema using the SQL editor in Supabase:
`supabase/migrations/01_initial_schema.sql`

## 🛠️ Project Structure
```text
RemoteRadar/
├── backend/          # FastAPI application
├── frontend/         # Next.js application
├── supabase/         # Database migrations and config
├── docker-compose.yml
└── README.md
```

## 📜 License
MIT
