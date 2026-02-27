# 🚀 Quick Start Guide - PRGI Title Verification System

## Step 1: Start the Backend Server

Choose ONE of these options:

### Option A: PowerShell (Recommended)
```powershell
.\start-backend.ps1
```

### Option B: Command Prompt (CMD)
```cmd
start-backend.bat
```

### Option C: Manual Start
```bash
cd backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

> ⏱️ **First time startup may take 30-60 seconds** as it loads the AI model

## Step 2: Open the Frontend

Once you see "Application startup complete", **double-click** one of these:
- `frontend/index.html` - Opens in your default browser

Or if you prefer a local web server:
```bash
cd frontend
python -m http.server 8001
```
Then open: http://localhost:8001

## Step 3: Verify a Title

1. **Type a title** in the input field
   - Example: "Breaking News Today"
   
2. **Click "Analyze Now"** or press Enter

3. **See the results:**
   - ✅ GREEN = Title is safe and unique
   - ❌ RED = Title conflicts with existing titles or violates rules

## 📊 What Gets Checked

1. **Rule Violations** - Banned words:
   - police, army, crime, cbi, cid
   
2. **Periodicity Check** - Not allowed:
   - daily, weekly, monthly

3. **String Similarity** - 0-100% match with existing titles

4. **Semantic Similarity** - AI-based meaning comparison

5. **Probability Score** - Likelihood that title is unique (0-100%)

## 🔗 API Details

### Check Backend Status
```bash
curl http://127.0.0.1:8000
```

### Interactive API Docs
Open: http://127.0.0.1:8000/docs

### Test a Title via API
```bash
curl -X POST http://127.0.0.1:8000/verify \
  -H "Content-Type: application/json" \
  -d '{"title": "Your Title Here"}'
```

## Example Response
```json
{
  "status": "ACCEPTABLE",
  "reason": "Title is unique",
  "probability": 92
}
```

## ⚠️ Troubleshooting

### "Backend connection failed!"
✅ Issue: Backend server not running
- Make sure you started the backend first
- Check that port 8000 is not blocked
- Port 8000 should show "Uvicorn running" message

### Frontend shows "ANALYZING..." forever
✅ Issue: Model is still loading
- Wait 30-60 seconds on first run
- Models load automatically from internet
- Check internet connection

### Port 8000 Already in Use
- Change backend port in `backend/main.py` (line with `--port`)
- Update frontend `BACKEND_URL` in `index.html` accordingly

## 📁 File Structure

```
Nlp/
├── README.md                 # Full documentation
├── start-backend.ps1         # PowerShell startup script
├── start-backend.bat         # CMD startup script
│
├── backend/
│   ├── main.py              # FastAPI server
│   ├── rules.py             # Rule validation logic
│   ├── similarity.py        # String matching
│   ├── embeddings.py        # AI similarity model
│   └── data/
│       └── titles.csv       # 15 test titles
│
└── frontend/
    ├── index.html           # Web UI (open this!)
    └── app.py              # Streamlit option (alt)
```

## 🎯 Next Steps

- Modify `backend/data/titles.csv` to add/remove titles
- Update rule lists in `backend/rules.py`
- Customize frontend styling in `frontend/index.html`
- Change backend URL in line 151 of `index.html` if needed

---

**Status**: ✅ Ready to use!  
**Questions?** Check the full README.md file

