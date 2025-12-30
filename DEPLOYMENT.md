# RagaSuno Cloud Deployment Guide

## Deployment Options & Cost Analysis

### Option 1: Streamlit Community Cloud (RECOMMENDED FOR START)
**Cost: FREE**

**Pros:**
- Zero cost
- One-click deploy from GitHub
- Auto-updates on git push
- SSL included
- Works great on mobile browsers

**Cons:**
- Apps sleep after inactivity (wakes on visit)
- Limited to 1GB RAM
- Public apps only (or private with Teams plan)

**Setup:**
1. Push code to GitHub repository
2. Go to https://share.streamlit.io
3. Connect your GitHub account
4. Select repository and branch
5. Set main file path: `app/main.py`
6. Deploy!

**URL Format:** `https://ragasuno-yourusername.streamlit.app`

---

### Option 2: Google Cloud Run
**Cost: ~$0-5/month for light usage**

Google Cloud Run is pay-per-use with a generous free tier:
- 2 million requests/month FREE
- 360,000 GB-seconds of memory FREE
- 180,000 vCPU-seconds FREE

For personal use (few requests per day), this is essentially FREE.

**Setup:**

```bash
# 1. Install Google Cloud CLI
# https://cloud.google.com/sdk/docs/install

# 2. Authenticate
gcloud auth login

# 3. Set project
gcloud config set project YOUR_PROJECT_ID

# 4. Enable required APIs
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com

# 5. Build and deploy
gcloud run deploy ragasuno \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 512Mi \
  --cpu 1 \
  --min-instances 0 \
  --max-instances 1
```

**Estimated Monthly Cost:**
- Light usage (10 requests/day): $0-1
- Medium usage (100 requests/day): $1-3
- Heavy usage (1000 requests/day): $5-10

---

### Option 3: Railway.app
**Cost: $5/month (Hobby plan)**

**Pros:**
- Simple deployment
- Good uptime
- Easy scaling

**Setup:**
1. Connect GitHub repo to Railway
2. Set start command: `streamlit run app/main.py --server.port=$PORT`
3. Deploy

---

### Option 4: Render.com
**Cost: FREE tier available, $7/month for always-on**

**Free Tier:**
- 750 hours/month
- Sleeps after 15 min inactivity

**Setup:**
1. Connect GitHub
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `streamlit run app/main.py --server.port=$PORT --server.address=0.0.0.0`

---

## Recommendation for Your Use Case

**Start with: Streamlit Community Cloud (FREE)**

Reasons:
1. Zero cost to start
2. Perfect for personal/solo use
3. Mobile-friendly out of the box
4. Easy to share with Thinnai community later
5. Can always migrate to Cloud Run if you need more power

**Migrate to Cloud Run when:**
- You need always-on availability
- You want to add API endpoints for future mobile app
- You need more than 1GB RAM
- You want custom domain

---

## Mobile App Experience

Streamlit works great as a Progressive Web App (PWA) on mobile:

### Add to Home Screen (iOS)
1. Open the Streamlit app URL in Safari
2. Tap Share button
3. Tap "Add to Home Screen"
4. Name it "RagaSuno"

### Add to Home Screen (Android)
1. Open the Streamlit app URL in Chrome
2. Tap three-dot menu
3. Tap "Add to Home Screen"
4. Name it "RagaSuno"

This gives you an app-like experience without building a native app!

---

## Database Persistence

The current implementation uses session state (in-memory). For persistent history across sessions:

### Option A: Streamlit + Google Sheets (FREE)
```python
# Add to requirements.txt
gspread
google-auth

# Use Google Sheets as database
# Tutorial: https://docs.streamlit.io/knowledge-base/tutorials/databases/private-gsheet
```

### Option B: Streamlit + Supabase (FREE tier)
```python
# Add to requirements.txt
supabase

# Use Supabase PostgreSQL
# Tutorial: https://docs.streamlit.io/knowledge-base/tutorials/databases/supabase
```

### Option C: Cloud Run + Cloud SQL
For production-grade persistence with Cloud Run:
- Cloud SQL PostgreSQL: ~$10/month minimum
- Better for high-traffic scenarios

---

## Quick Start Commands

```bash
# Local development
cd raga-suno-project
pip install -r requirements.txt
streamlit run app/main.py

# Deploy to Streamlit Cloud
# Just push to GitHub and connect at share.streamlit.io

# Deploy to Google Cloud Run
gcloud run deploy ragasuno --source . --region us-central1 --allow-unauthenticated
```

---

## Environment Variables (if needed)

Create `.streamlit/secrets.toml` for sensitive config:

```toml
# .streamlit/secrets.toml (DO NOT commit to git)

[database]
url = "your-database-url"

[google]
service_account = "your-service-account-json"
```

Add to `.gitignore`:
```
.streamlit/secrets.toml
```

---

## Summary

| Platform | Cost | Best For |
|----------|------|----------|
| Streamlit Cloud | FREE | Starting out, personal use |
| Google Cloud Run | $0-5/mo | API needs, always-on |
| Railway | $5/mo | Simple paid option |
| Render | $0-7/mo | Middle ground |

**My recommendation:** Start FREE with Streamlit Cloud. If you love it and use it daily, upgrade to Cloud Run later.
