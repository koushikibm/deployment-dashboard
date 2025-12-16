# 🚀 Quick Start Guide

This project has TWO versions you can run:

## 1️⃣ DEMO Version (For Manager Presentation)
**File:** `dashboard-DEMO.html`

### ✅ What it shows:
- Beautiful dashboard with sample data
- All features and UI layout
- No backend needed
- Perfect for demonstrations

### 🎯 How to run:
```bash
# Just open the file in your browser!
# Double-click dashboard-DEMO.html
# OR
open dashboard-DEMO.html  # macOS
xdg-open dashboard-DEMO.html  # Linux
start dashboard-DEMO.html  # Windows
```

**That's it!** No installation, no setup, works immediately.

---

## 2️⃣ PRODUCTION Version (With Real Data)
**Files:** `backend_api.py` + `dashboard-PRODUCTION.html`

### ✅ What it does:
- Connects to real PMC, Jira, Slack APIs
- Shows live deployment data
- Requires backend server

### 🎯 How to run:

#### Step 1: Install Python dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Configure credentials (Optional for now)
```bash
cp .env.example .env
# Edit .env with your API keys when ready
```

#### Step 3: Start the backend server
```bash
python backend_api.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

#### Step 4: Open the dashboard
Open `dashboard-PRODUCTION.html` in your browser

**Note:** Production version currently uses mock data until you configure real API credentials in `.env`

---

## 📊 For Your Manager Demo

### Recommended Flow:

1. **Show the DEMO first** (`dashboard-DEMO.html`)
   - Opens instantly
   - Looks professional
   - Shows all features
   - No technical issues

2. **Explain the architecture**
   - Show the mockup represents the final UI
   - Explain how it will connect to real APIs
   - Reference the technical details in README.md

3. **If manager asks to see it working:**
   - Start the backend: `python backend_api.py`
   - Open `dashboard-PRODUCTION.html`
   - Currently shows same data but demonstrates the API connection

---

## 🆚 Quick Comparison

| Feature | DEMO | PRODUCTION |
|---------|------|------------|
| Setup Time | 0 seconds | 2 minutes |
| Backend Required | ❌ No | ✅ Yes |
| Real Data | ❌ Mock | ✅ With credentials |
| Best For | Presentations | Actual use |
| Risk of Failure | None | API issues possible |

---

## 💡 Pro Tips for Demo

### DEMO Version (Recommended for manager):
- ✅ Always works
- ✅ Looks professional
- ✅ No dependencies
- ✅ Fast to show

### What to say:
> "This is the dashboard UI mockup showing how deployment tracking will look. 
> Once we get PMC API access from Liel, this will pull real data from 
> PMC, Jira, and Slack automatically. The backend is already built and 
> ready to integrate."

---

## 🔧 Troubleshooting

### DEMO won't open:
- Just double-click the file
- Or drag it into your browser

### PRODUCTION shows "Connection Error":
- Make sure backend is running: `python backend_api.py`
- Check if you see "Uvicorn running on http://0.0.0.0:8000"
- Verify port 8000 is not in use: `lsof -i :8000`

### Backend won't start:
```bash
# Check Python version (need 3.9+)
python --version

# Install dependencies again
pip install -r requirements.txt

# Try running with more details
python backend_api.py --reload
```

---

## 📝 Next Steps After Demo

1. ✅ Get manager approval
2. ✅ Open PMC ticket for API certificate
3. ✅ Get Jira API token
4. ✅ Get Slack bot token
5. ✅ Configure `.env` file
6. ✅ Test with real data
7. ✅ Request IBM IT server for hosting

---

## 📧 Questions?

Contact: Koushik Hathwar
Email: koushik.hathwar@ibm.com
CSP Ticket: TS020841169
