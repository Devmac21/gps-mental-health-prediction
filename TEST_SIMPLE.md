# Simple Test Instructions

## The Backend is Running!

Your backend server is running on **port 8001** (PID: 16552)

## Test It:

### 1. Open Your Browser
Go to these URLs:

**Health Check:**
```
http://localhost:8001/health
```

**API Documentation (Interactive):**
```
http://localhost:8001/docs
```

**Root Endpoint:**
```
http://localhost:8001/
```

You should see JSON responses!

---

## If You Don't See Anything:

The backend might have crashed. Do this:

### Step 1: Stop All Python Processes
Press **Ctrl+C** in the terminal where backend is running

### Step 2: Restart Clean
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction\backend
python main.py
```

### Step 3: Wait 3 Seconds
Let it fully start

### Step 4: Test in Browser
Open: http://localhost:8001/docs

---

## What You Should See:

At http://localhost:8001/docs:
- Interactive API documentation (Swagger UI)
- List of endpoints (GPS, Environmental, Prediction)
- Ability to test API calls

At http://localhost:8001/health:
```json
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2026-02-05T..."
}
```

---

## Once Backend Works:

Start the frontend:
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction\frontend
npm install
npm start
```

Or double-click `start_frontend.bat`

---

## Current Status:
✅ Backend process started (PID: 16552)
✅ Listening on port 8001
⏳ Waiting for you to test in browser
❌ If not working, restart as described above

---

**Pro Tip:** Keep the terminal window open where the backend is running. You'll see request logs there when you access the API!
