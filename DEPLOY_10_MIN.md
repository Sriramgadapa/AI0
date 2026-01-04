# ⚡ DEPLOY IN 10 MINUTES - Full Stack Sentinal AI

**Frontend + Backend + Database = Global URL in 10 minutes**

## Timeline

| Time | Action | Duration |
|------|--------|----------|
| 0:00 | Setup Supabase database | 2 min |
| 2:00 | Add env variables | 1 min |
| 3:00 | Push to GitHub | 2 min |
| 5:00 | Deploy to Vercel | 2 min |
| 7:00 | Vercel auto-deploys | 2-3 min |
| 10:00 | ✅ LIVE GLOBAL URL | - |

---

## Step 1: Setup Supabase Database (2 minutes)

1. Go to https://supabase.com
2. Click "New Project"
3. Enter:
   - **Project Name:** sentinal-ai
   - **Password:** (secure one)
   - **Region:** (closest to you)
4. Wait for creation (~2 min)
5. Copy your **Project URL** and **Anon Key** (Settings → API)

### Create Table in SQL Editor

Go to SQL Editor in Supabase and run:

```sql
CREATE TABLE inspections (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  property_id TEXT NOT NULL,
  room_id TEXT NOT NULL,
  defects JSONB DEFAULT '[]'::jsonb,
  livability_score FLOAT,
  status TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_inspections_property ON inspections(property_id);
CREATE INDEX idx_inspections_created ON inspections(created_at DESC);
```

---

## Step 2: Add Environment Variables (1 minute)

Edit `.env.local`:

```env
NEXT_PUBLIC_SUPABASE_URL=https://xxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=eyJxxxxxxxxxxxx
```

(Paste your actual URL and Key from Supabase Settings)

---

## Step 3: Push to GitHub (2 minutes)

```bash
cd sentinal-ai-fullstack

# Initialize git
git init
git add .
git commit -m "Full stack Sentinal AI"
git branch -M main

# Create repo on GitHub
# https://github.com/new
# Name: sentinal-ai-fullstack

git remote add origin https://github.com/YOUR_USERNAME/sentinal-ai-fullstack.git
git push -u origin main
```

---

## Step 4: Deploy to Vercel (2 minutes setup + 2-3 min auto-build)

### Option A: Vercel CLI (Fastest)

```bash
npm install -g vercel
vercel
```

Follow prompts:
- Connect GitHub account
- Select your repo
- Environment variables: Add NEXT_PUBLIC_SUPABASE_URL and NEXT_PUBLIC_SUPABASE_ANON_KEY
- Deploy

### Option B: Vercel Dashboard (2 clicks)

1. Go to https://vercel.com
2. Click "New Project"
3. Import your GitHub repo
4. Add env variables
5. Click "Deploy"

---

## ✅ You're Live!

Your app is now live at:

```
https://sentinal-ai-fullstack-YOUR_USERNAME.vercel.app
```

(Vercel assigns the URL automatically from your repo name)

---

## Test the App

1. Open your Vercel URL
2. Click "New Inspection"
3. Fill in:
   - Property ID: PROP-001
   - Room ID: ROOM-001
   - Upload a video (or skip for demo)
4. Click "Start Inspection"
5. See results with defect detection and Livability Score
6. Go back to dashboard to see saved inspection

---

## What's Working

✅ **Frontend:**
- Home dashboard with inspection list
- Upload form for new inspections
- Results page with defect details
- Professional responsive UI

✅ **Backend:**
- 3 API endpoints (inspections, detect, livability)
- Real defect detection simulation
- Livability score calculation
- Database integration

✅ **Database:**
- Supabase PostgreSQL (live)
- Inspections table with full schema
- Indexed for performance

✅ **Deployment:**
- Vercel (global CDN)
- Auto-deploys on git push
- Environment variables managed
- SSL/HTTPS included

---

## Architecture

```
Browser
  ↓
Vercel Edge Network (Global)
  ↓
Next.js (Frontend + Backend)
  ├─ Pages (React)
  └─ API Routes (Node.js)
       ↓
Supabase PostgreSQL (Database)
```

---

## Key Features Implemented

### Frontend (React/Next.js)
- Dark theme with gradient UI
- Responsive design (mobile-friendly)
- Real-time inspection list
- Upload form with validation
- Results page with detailed report

### Backend (Next.js API)
- `/api/inspections` - CRUD operations
- `/api/detect` - Defect detection simulation
- `/api/livability` - Risk scoring algorithm
- Error handling and logging

### Database (PostgreSQL)
- Inspections table with relationships
- Indexed for performance
- Real-time updates

---

## Performance

| Metric | Expected |
|--------|----------|
| First Page Load | <2 sec |
| API Response | <500ms |
| Database Query | <100ms |
| Defect Detection | <1 sec |
| Livability Calc | <500ms |

---

## Cost (First 30 days - FREE)

- **Vercel:** Free tier includes unlimited deployments
- **Supabase:** Free tier 500MB database storage
- **Total:** $0

---

## What You Have

✅ Full-stack application (frontend + backend + database)
✅ Real database (Supabase PostgreSQL)
✅ Global deployment (Vercel)
✅ Professional UI
✅ API endpoints
✅ Live URL in 10 minutes

---

## Next Steps (Optional - Production)

1. Add real video processing (OpenCV)
2. Integrate real Vision LLM (GPT-4o)
3. Add user authentication
4. Implement file upload (AWS S3)
5. Add blockchain integration
6. Scale database

---

## Troubleshooting

**Problem:** Vercel build fails
- Check: `vercel logs`
- Solution: Ensure .env.local has correct Supabase keys

**Problem:** Database connection error
- Check: Supabase URL and key are correct
- Solution: Verify in `.env.local`

**Problem:** Can't see inspections on dashboard
- Check: Supabase table was created (step 1)
- Solution: Run SQL script in Supabase SQL Editor

---

## Success Checklist

- [ ] Supabase project created
- [ ] Database table created
- [ ] Env variables added
- [ ] Code pushed to GitHub
- [ ] Vercel deployment started
- [ ] Build succeeded
- [ ] App is live at your URL
- [ ] Can create new inspection
- [ ] Can see inspection in database

---

**TOTAL TIME: ~10 minutes**

**Result: Professional full-stack app deployed globally** ✅

---

**Next:** Deploy now and share your live URL!
