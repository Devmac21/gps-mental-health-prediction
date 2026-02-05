# SIMPLE FIX - Do This First!

## Problem
Windows is blocking the installation of some Python packages.

## Solution (Choose ONE):

### Option A: Run as Administrator (EASIEST)
1. **Right-click** on `ADMIN_FIX.bat`
2. Select **"Run as administrator"**
3. Wait for it to finish
4. Then double-click `start_backend.bat`

### Option B: Manual Command (Alternative)
Open **PowerShell as Administrator** and run:
```powershell
cd "C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction"
pip install --upgrade --force-reinstall pytz geopy
```

---

## After the Fix

Once pytz is installed:

1. **Start Backend**: Double-click `start_backend.bat`
2. **Start Frontend**: Double-click `start_frontend.bat`
3. **Open Browser**: Go to http://localhost:3000

---

## Still Not Working?

Try this minimal test:
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction\backend
python -c "import pytz; print('pytz works!')"
```

If it says "pytz works!" then run:
```bash
python main.py
```

---

## Alternative: Use Virtual Environment

If nothing else works:

```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy aiohttp requests pytz geopy python-dotenv
cd backend
python main.py
```

This creates an isolated environment where we have full permissions.
