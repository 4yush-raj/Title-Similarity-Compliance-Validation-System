# PRGI Title Verification System

A full-stack application that verifies title uniqueness using rule-based checks and semantic similarity analysis.

## 🏗️ Project Structure

```
├── backend/
│   ├── main.py              # FastAPI backend server
│   ├── rules.py             # Title rule validation
│   ├── similarity.py        # String similarity checks  
│   ├── embeddings.py        # Semantic similarity using sentence transformers
│   └── data/
│       └── titles.csv       # Database of existing titles
│
├── frontend/
│   ├── index.html           # Web UI for title verification
│   └── app.py              # (Alternative Streamlit app)
│
└── myvenv/                  # Python virtual environment
```

## 🚀 How to Run

### 1. **Start the Backend Server**

Open a terminal and run:

```bash
cd backend
uvicorn main.py --reload --host 127.0.0.1 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

Note: The first run may take a moment as it loads the sentence transformer model.

### 2. **Open the Frontend**

Once the backend is running, open the `index.html` file in your web browser:
- Simply double-click `frontend/index.html` in File Explorer, or
- Use a local web server if you prefer (recommended for development):
  ```bash
  python -m http.server 8001 --directory frontend
  ```
  Then navigate to `http://localhost:8001`

### 3. **Verify a Title**

1. Enter a title in the input field
2. Click "Analyze Now" or press Enter
3. The system will:
   - Check against banned words (police, army, crime, cbi, cid)
   - Check against periodicity terms (daily, weekly, monthly)
   - Compare string similarity with existing titles (0-100%)
   - Perform semantic similarity analysis 
   - Return a risk assessment and uniqueness probability

## 📊 API Endpoints

### GET /
Returns API information and available endpoints
```bash
curl http://127.0.0.1:8000
```

### POST /verify
Verifies a title and returns similarity assessment

**Request:**
```json
{
  "title": "Your Title Here"
}
```

**Response:**
```json
{
  "status": "ACCEPTABLE" or "REJECTED",
  "reason": "Explanation of the decision",
  "probability": 85
}
```

**Status Values:**
- `ACCEPTABLE`: Title is unique and safe to use
- `REJECTED`: Title conflicts with existing title or violates rules

## 🔧 Configuration

### Backend Settings
- **Host:** 127.0.0.1 (localhost)
- **Port:** 8000
- **CORS:** Enabled for all origins

To change the backend URL in the frontend, edit `frontend/index.html`:
```javascript
const BACKEND_URL = "http://127.0.0.1:8000"; // Change this line
```

### Models Used
- **Semantic Similarity:** `all-MiniLM-L6-v2` (sentence-transformers)
- **String Matching:** RapidFuzz ratio algorithm
- **Phonetic Matching:** Jellyfish soundex

## 🛠️ Requirements

All dependencies are installed in `myvenv/`. Key packages:
- FastAPI 0.121.3
- pandas 2.3.3
- torch 2.10.0
- sentence-transformers 5.2.3
- rapidfuzz 3.14.3
- jellyfish 1.2.1
- uvicorn 0.41.0

## ⚙️ Troubleshooting

### "Backend connection failed!"
- Ensure the uvicorn server is running on port 8000
- Check that no firewall is blocking port 8000
- Verify the `titles.csv` file exists in `backend/data/`

### Model Loading Takes Long Time
- The first run downloads and caches the sentence transformer model (~135 MB)
- Subsequent runs will be faster as it uses the cached model

### CORS Errors
- The backend has CORS enabled for all origins - should work from any domain
- Verify the backend is running before opening the frontend

## 📝 License

Internal use only - Title verification for news publications

