# DEPLOYMENT_GUIDE.md

## 🚀 Deploy to Streamlit Cloud (2 minutes)

### Option A: Quick Deployment (Recommended)

1. **Create a GitHub repository**
   ```bash
   cd sentinal-ai-mvp
   git init
   git add .
   git commit -m "Initial commit: Sentinal AI MVP"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/sentinal-ai-mvp.git
   git push -u origin main
   ```

2. **Deploy to Streamlit Cloud**
   - Go to https://streamlit.io/cloud
   - Click "New app"
   - Select:
     - Repository: `YOUR_USERNAME/sentinal-ai-mvp`
     - Branch: `main`
     - Main file path: `app.py`
   - Click "Deploy"

3. **Wait 2-3 minutes** for deployment
4. **Get your live URL:** `https://sentinal-ai-mvp.streamlit.app`

### Option B: Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py

# Open browser to http://localhost:8501
```

### Option C: Docker (for production)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

Then:
```bash
docker build -t sentinal-ai .
docker run -p 8501:8501 sentinal-ai
```

---

## 📋 Pre-Deployment Checklist

- [x] All Python files are syntactically correct
- [x] `requirements.txt` has all dependencies
- [x] `.gitignore` excludes build files
- [x] `README.md` explains the project
- [x] `DEMO_SCRIPT.md` has talking points
- [x] `app.py` runs without errors locally
- [x] Core modules (`video_processor.py`, `defect_detector.py`, `livability.py`) are complete
- [x] Mock data files exist (`mock_data.json`, `building_codes.json`)

---

## 🧪 Test Locally First

```bash
# 1. Install packages
pip install -r requirements.txt

# 2. Run the app
streamlit run app.py

# 3. Test the workflow:
#    - Click "Use demo video?" checkbox
#    - System should extract frames in <5 seconds
#    - Should detect 3-5 defects
#    - Should show Livability Score
#    - Navigate to Tab 3 for advanced features

# 4. Upload a real video (optional):
#    - Use any MP4 file (<200MB)
#    - Should process same way
```

---

## 🔧 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'cv2'`
**Solution:** 
```bash
pip install opencv-python
```

### Issue: `ImportError: libGL.so.1`
**Solution (Linux servers):**
```bash
apt-get install libgl1-mesa-glx
pip install opencv-python-headless  # Instead of opencv-python
```

### Issue: Streamlit Cloud deployment fails
**Check:**
1. Is `requirements.txt` in root directory?
2. Is `app.py` in root directory?
3. Are there any circular imports in core modules?
4. Try: `streamlit run app.py` locally first

### Issue: Video upload is slow
- Streamlit Cloud has 200MB limit
- Use <2-minute videos (<100MB)
- Or enable demo mode with checkbox

---

## 📊 Performance Expectations

| Operation | Time | Notes |
|-----------|------|-------|
| Page load | 2-3 sec | Streamlit lazy loading |
| Video upload | 5-30 sec | Depends on file size |
| Frame extraction | 2-5 sec | OpenCV processing |
| Defect detection | 1-2 sec | Visual cue analysis |
| Livability calc | <1 sec | Instant |
| **Total end-to-end** | **10-40 sec** | Impressive demo speed |

---

## 🔐 Security Notes

- ✅ No API keys needed (all mock data)
- ✅ No external databases (in-memory only)
- ✅ No personal data stored (per-session only)
- ✅ Safe to deploy publicly

**Production considerations:**
- Add user authentication (Streamlit Secrets)
- Integrate with Snowflake for persistence
- Implement RBAC (Inspector, Owner, Tenant, Auditor)
- Encrypt video uploads
- GDPR compliance for EU users

---

## 📈 Scaling to Production

### Phase 1 (MVP - Current)
- Streamlit Cloud hosting
- In-memory data (no persistence)
- Mock LLM responses

### Phase 2 (Production-Ready)
- Snowflake backend integration
- Real Cortex Vision LLM
- Document AI for PDF processing
- User authentication
- RBAC + Row-Level Security

### Phase 3 (Enterprise)
- Multi-tenant SaaS
- Real blockchain (Polygon)
- IoT sensor integration
- Advanced 3D reconstruction (NeRF)
- Smart Contract escrow

---

## 📞 Support & Resources

- **Streamlit Docs:** https://docs.streamlit.io/
- **OpenCV Docs:** https://docs.opencv.org/
- **GitHub Issues:** Create issue in repo
- **Community:** Streamlit Slack channel

---

## ✨ Post-Deployment

After getting your live link:

1. **Test the URL** from multiple devices
2. **Share with judges:** `https://YOUR-APP.streamlit.app`
3. **Record demo video** (screen capture + audio)
4. **Create pitch deck** with slides
5. **Practice 5-minute demo** using DEMO_SCRIPT.md

---

**Estimated deployment time: 5-10 minutes total**

Good luck! 🚀
