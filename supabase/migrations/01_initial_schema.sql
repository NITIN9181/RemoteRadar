-- RemoteRadar Initial Database Schema
-- Last Updated: 2024-04-16

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ── ENUMS ────────────────────────────────────────────────────────────────────

-- Role Categories
DO $$ BEGIN
    CREATE TYPE role_category AS ENUM ('ai_ml', 'sde', 'data_science', 'data_analyst', 'mlops', 'intern', 'other');
EXCEPTION
    WHEN duplicate_object THEN null;
END $$;

-- Application Status
DO $$ BEGIN
    CREATE TYPE application_status AS ENUM ('wishlist', 'applied', 'oa', 'interview', 'offer', 'rejected', 'ghosted');
EXCEPTION
    WHEN duplicate_object THEN null;
END $$;


-- ── TABLES ───────────────────────────────────────────────────────────────────

-- 1. Jobs Table
CREATE TABLE IF NOT EXISTS jobs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source VARCHAR(50) NOT NULL,
    source_id VARCHAR(100),
    title VARCHAR(200) NOT NULL,
    title_normalized VARCHAR(200),
    company VARCHAR(200) NOT NULL,
    company_normalized VARCHAR(200),
    description TEXT,
    description_excerpt VARCHAR(500),
    url TEXT NOT NULL,
    location_raw VARCHAR(200),
    is_remote BOOLEAN DEFAULT TRUE,
    india_eligible SMALLINT DEFAULT -1, -- 1 : Yes, 0 : No, -1 : Unclear
    role_category VARCHAR(50),
    seniority_level VARCHAR(50) DEFAULT 'unclear',
    is_fresher_friendly BOOLEAN DEFAULT FALSE,
    skills_required TEXT[] DEFAULT '{}',
    skills_nice_to_have TEXT[] DEFAULT '{}',
    skill_match_score FLOAT DEFAULT 0.0,
    salary_min INTEGER,
    salary_max INTEGER,
    salary_raw VARCHAR(200),
    is_scam_flagged BOOLEAN DEFAULT FALSE,
    scam_flags TEXT[] DEFAULT '{}',
    dedup_hash VARCHAR(64) UNIQUE NOT NULL,
    posted_at TIMESTAMPTZ,
    scraped_at TIMESTAMPTZ DEFAULT NOW(),
    expires_at TIMESTAMPTZ,
    is_active BOOLEAN DEFAULT TRUE,
    relevance_score FLOAT DEFAULT 0.0
);

-- 2. Applications Table
CREATE TABLE IF NOT EXISTS applications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    job_id UUID REFERENCES jobs(id) ON DELETE SET NULL,
    company VARCHAR(200) NOT NULL,
    role_title VARCHAR(200) NOT NULL,
    job_url TEXT,
    status application_status DEFAULT 'wishlist' NOT NULL,
    applied_date DATE,
    resume_version VARCHAR(100),
    cover_letter_used BOOLEAN DEFAULT FALSE,
    referral_contact VARCHAR(200),
    salary_discussed VARCHAR(200),
    interview_notes TEXT,
    rejection_reason VARCHAR(500),
    follow_up_date DATE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Companies Table
CREATE TABLE IF NOT EXISTS companies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(200) UNIQUE NOT NULL,
    careers_url TEXT,
    linkedin_url TEXT,
    glassdoor_url TEXT,
    tech_stack TEXT[] DEFAULT '{}',
    company_type VARCHAR(50),
    hires_from_india BOOLEAN DEFAULT TRUE,
    hires_freshers BOOLEAN,
    notes TEXT,
    is_watching BOOLEAN DEFAULT TRUE,
    last_checked TIMESTAMPTZ
);

-- 4. User Profile Table (Single row for personal tool)
CREATE TABLE IF NOT EXISTS user_profile (
    id INTEGER PRIMARY KEY CHECK (id = 1), -- Enforce single row
    skills TEXT[] DEFAULT '{}',
    target_roles TEXT[] DEFAULT '{}',
    experience_years FLOAT DEFAULT 0.0,
    alert_email VARCHAR(200),
    alert_min_match_score FLOAT DEFAULT 0.6,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);


-- ── INDEXES ───────────────────────────────────────────────────────────────────

CREATE INDEX IF NOT EXISTS idx_jobs_relevance ON jobs (relevance_score DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_active ON jobs (is_active) WHERE is_active = TRUE;
CREATE INDEX IF NOT EXISTS idx_apps_status ON applications (status);
CREATE INDEX IF NOT EXISTS idx_jobs_india ON jobs (india_eligible);
CREATE INDEX IF NOT EXISTS idx_jobs_dedup ON jobs (dedup_hash);


-- ── RLS (Row Level Security) ─────────────────────────────────────────────────
-- Disabled by default for single-user personal tool (as per requirements),
-- but we enable it and add a bypass for the service_role.

ALTER TABLE jobs ENABLE ROW LEVEL SECURITY;
ALTER TABLE applications ENABLE ROW LEVEL SECURITY;
ALTER TABLE companies ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_profile ENABLE ROW LEVEL SECURITY;

-- Simple policies allowing everything for authenticated service role
CREATE POLICY "Allow all to service_role" ON jobs FOR ALL USING (auth.role() = 'service_role');
CREATE POLICY "Allow all to service_role" ON applications FOR ALL USING (auth.role() = 'service_role');
CREATE POLICY "Allow all to service_role" ON companies FOR ALL USING (auth.role() = 'service_role');
CREATE POLICY "Allow all to service_role" ON user_profile FOR ALL USING (auth.role() = 'service_role');
