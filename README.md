# Sentinal AI - Full Stack Application

**Enterprise Safety Intelligence Platform**

## Tech Stack

- **Frontend:** Next.js 14 (React 18)
- **Backend:** Next.js API Routes
- **Database:** Supabase PostgreSQL
- **Deployment:** Vercel
- **Styling:** Tailwind CSS

## Features

✅ Video inspection upload
✅ AI-powered defect detection
✅ Livability score calculation
✅ Real-time dashboard
✅ Inspection history
✅ Professional UI

## Quick Start

### 1. Setup Supabase (5 minutes)

```bash
# Go to https://supabase.com
# Create new project
# Copy your URL and anon key

# In .env.local, add:
NEXT_PUBLIC_SUPABASE_URL=your_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_key

# Create table in Supabase SQL editor:
CREATE TABLE inspections (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  property_id TEXT NOT NULL,
  room_id TEXT NOT NULL,
  defects JSONB DEFAULT '[]',
  livability_score FLOAT,
  status TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);
```

### 2. Install & Run Locally

```bash
npm install
npm run dev
# Open http://localhost:3000
```

### 3. Deploy to Vercel (2 minutes)

```bash
npm install -g vercel
vercel
```

## API Endpoints

- `GET /api/inspections` - Get all inspections
- `POST /api/inspections` - Create new inspection
- `POST /api/detect` - Run defect detection
- `POST /api/livability` - Calculate livability score

## File Structure

```
pages/
├── index.tsx          # Dashboard home
├── upload.tsx         # Upload new inspection
├── results/[id].tsx   # Inspection results
└── api/
    ├── inspections.ts # Database operations
    ├── detect.ts      # AI defect detection
    └── livability.ts  # Risk scoring

lib/
└── supabase.ts        # Database client

styles/
└── globals.css        # Tailwind CSS

components/           # Reusable components (future)
```

## Environment Variables

- `NEXT_PUBLIC_SUPABASE_URL` - Your Supabase project URL
- `NEXT_PUBLIC_SUPABASE_ANON_KEY` - Your Supabase anon key

## Deployment Status

- **Build Time:** 2-3 minutes
- **Deploy Time:** 1-2 minutes
- **Total to Live:** ~5 minutes

## Next Steps

1. Set up Supabase database
2. Add environment variables
3. Deploy to Vercel
4. Share live URL
