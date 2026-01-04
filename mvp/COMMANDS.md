# QUICK REFERENCE - Copy-Paste Commands

## For Impatient People (Just Run These)

### Setup (Run once)
```powershell
# Navigate to project
cd "d:\New folder (4)\sentinal-ai-mvp"

# Configure git (one-time)
git config --global user.email "YOUR_EMAIL@gmail.com"
git config --global user.name "Your Name"

# Initialize repo
git init
git add .
git commit -m "Initial commit: Sentinal AI MVP"
git branch -M main
```

### Push to GitHub (Run once)
```powershell
# First, go to https://github.com/new
# Create a repo named "sentinal-ai-mvp" (keep it empty, don't add README)
# Then run:

git remote add origin https://github.com/YOUR_USERNAME/sentinal-ai-mvp.git
git push -u origin main
```

### Deploy to Streamlit Cloud (Automatic)
1. Go to https://streamlit.io/cloud
2. Click "New app"
3. Select repo, branch, and app.py
4. Click "Deploy"
5. Wait 10-15 minutes
6. Get URL: `https://sentinal-ai-mvp.streamlit.app`

---

## Test Locally (Before Pushing to Cloud)
```powershell
# Install packages
pip install -r requirements.txt

# Run the app
streamlit run app.py

# Then open http://localhost:8501 in browser
```

---

## If You Make Changes

```powershell
# After editing files:
git add .
git commit -m "Fixed [what you fixed]"
git push

# Streamlit Cloud auto-detects and redeploys (takes 2-5 min)
# Check status at https://streamlit.io/cloud
```

---

## File Structure (What You're Pushing)
```
sentinal-ai-mvp/
├── app.py                          # Main app (Streamlit runs this)
├── requirements.txt                # Dependencies (pip install)
├── core/                           # Your code modules
│   ├── video_processor.py
│   ├── defect_detector.py
│   └── livability.py
├── mocks/                          # Mock data (JSON files)
│   ├── mock_data.json
│   └── building_codes.json
├── .streamlit/                     # Streamlit config
│   └── config.toml
├── .gitignore                      # Don't push temp files
├── README.md                       # Project description
├── QUICK_DEPLOY.md                 # This file
├── DEMO_SCRIPT.md                  # Talking points
└── DEPLOYMENT_GUIDE.md             # Full guide
```

---

## Estimated Timelines

| Task | Time |
|------|------|
| Setup + test locally | 3 min |
| Create GitHub account | 2 min |
| Push to GitHub | 2 min |
| Create Streamlit account | 2 min |
| Deploy on Streamlit Cloud | 2 min |
| Build & deploy (automatic) | 10-15 min |
| **TOTAL** | **25-30 min** |

---

## GitHub Repo URL Template
Replace `YOUR_USERNAME`:
```
https://github.com/YOUR_USERNAME/sentinal-ai-mvp
```

---

## Streamlit Cloud URL Template
```
https://sentinal-ai-mvp.streamlit.app
```

---

## Key Files to Know

| File | Purpose |
|------|---------|
| `app.py` | Everything Streamlit runs (3 tabs, UI, logic) |
| `core/video_processor.py` | Video → Frames |
| `core/defect_detector.py` | Frames → Defects (AI) |
| `core/livability.py` | Defects → Risk Score |
| `requirements.txt` | Python packages to install |
| `DEMO_SCRIPT.md` | What to say to judges |

---

## One-Liner Commands

### Check Python syntax (before pushing)
```powershell
python -m py_compile app.py core/*.py
```

### View current git status
```powershell
git status
```

### See git commit history
```powershell
git log --oneline
```

### Undo last commit (if needed)
```powershell
git reset --soft HEAD~1
```

---

## Judges' Useful Links

- **Live App:** https://sentinal-ai-mvp.streamlit.app
- **GitHub:** https://github.com/YOUR_USERNAME/sentinal-ai-mvp
- **Demo Script:** See DEMO_SCRIPT.md

---

**Ready? Let's go!** 🚀

Go to QUICK_DEPLOY.md for detailed step-by-step instructions.
