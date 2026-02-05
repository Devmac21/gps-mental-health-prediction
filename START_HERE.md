# 🚀 Quick Start Guide

## Step 1: Install Dependencies (ONE TIME ONLY)

### Backend Dependencies
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction
pip install -r requirements.txt
```

### Frontend Dependencies
```bash
cd frontend
npm install
```

## Step 2: Start the Backend

Open a terminal and run:
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction\backend
python main.py
```

✅ Backend will start at: http://localhost:8000
✅ API Docs available at: http://localhost:8000/docs

## Step 3: Start the Frontend (NEW TERMINAL)

Open a **NEW** terminal and run:
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction\frontend
npm start
```

✅ Dashboard will open at: http://localhost:3000

## Step 4: Generate Sample Data

Open a **THIRD** terminal:
```bash
cd C:\Users\HP\OneDrive\Desktop\Assignment\gps-mental-health-prediction
jupyter notebook
```

Then:
1. Open `notebooks/1_data_exploration.ipynb`
2. Run all cells (Cell → Run All)
3. Sample data will be generated in `data/raw/sample_gps_data.csv`

## Step 5: Test the Application

1. Open browser to http://localhost:3000
2. Go to "Data Upload" tab
3. Click "Download Sample CSV" OR use the generated file
4. Upload the CSV file
5. Explore the dashboard!

## Troubleshooting

### Backend won't start
- Make sure you're in the `backend` folder
- Check if port 8000 is already in use
- Install dependencies: `pip install -r requirements.txt`

### Frontend won't start
- Make sure you're in the `frontend` folder
- Install dependencies: `npm install`
- Check if port 3000 is already in use

### Can't see data
- Make sure both backend AND frontend are running
- Upload sample data first
- Check browser console for errors (F12)

## What to Check

✅ Backend running? → http://localhost:8000/health should show "healthy"
✅ Frontend running? → http://localhost:3000 should show dashboard
✅ Can upload data? → Go to Data Upload tab
✅ Can see charts? → Go to Dashboard tab after uploading data

## Features to Test

1. **Dashboard**: View mental health scores and trends
2. **GPS Tracker**: See interactive map with GPS trajectory
3. **Analytics**: Run movement and mental health predictions
4. **Data Upload**: Upload your own GPS CSV data

---

**Need help?** Check QUICKSTART.md or SETUP.md for detailed instructions.
