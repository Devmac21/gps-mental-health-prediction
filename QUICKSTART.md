# Quick Start Guide

Get the GPS Mental Health Prediction System running in under 10 minutes!

## Prerequisites Check

```bash
python --version  # Should be 3.8+
node --version    # Should be 16+
npm --version
git --version
```

## 5-Step Setup

### Step 1: Install Backend Dependencies (2 min)

```bash
# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies (2 min)

```bash
cd frontend
npm install
cd ..
```

### Step 3: Initialize Database (30 sec)

```bash
python -c "from backend.database.db_setup import init_db; init_db()"
```

### Step 4: Start Backend (30 sec)

```bash
cd backend
python main.py
```

Leave this terminal running. Backend will be at http://localhost:8000

### Step 5: Start Frontend (30 sec)

Open a NEW terminal:

```bash
cd frontend
npm start
```

Dashboard will open at http://localhost:3000

## First Use

### Generate Sample Data

1. Open browser to http://localhost:3000
2. Click "Data Upload" tab
3. Click "Download Sample CSV"
4. Upload the downloaded CSV file
5. Navigate to "Dashboard" to see results

### Or Use Jupyter Notebooks

```bash
# In project root with venv activated
jupyter notebook
```

Open `notebooks/1_data_exploration.ipynb` and run all cells to generate data.

## Test the System

### Test Backend API

Visit: http://localhost:8000/docs

Try the `/health` endpoint to verify it's running.

### Test Frontend

1. **Dashboard**: View mental health insights
2. **GPS Tracker**: See map visualization
3. **Analytics**: Run predictions
4. **Data Upload**: Upload GPS data

## Troubleshooting

### Port Already in Use

**Backend (8000):**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
kill $(lsof -ti:8000)
```

**Frontend (3000):**
```bash
# Set different port
set PORT=3001  # Windows
export PORT=3001  # Linux/Mac
```

### Module Not Found

```bash
# Backend
pip install -r requirements.txt --upgrade

# Frontend
cd frontend
rm -rf node_modules
npm install
```

### Import Errors in Notebooks

```python
import sys
sys.path.append('..')
```

## What's Included

✅ **Full-Stack Application**
- FastAPI backend (Python)
- React frontend (JavaScript)
- SQLite database
- REST API

✅ **GPS Data Processing**
- Data ingestion and validation
- Location tracking
- Movement classification
- Environmental data integration

✅ **Machine Learning**
- Movement classifier (walking, running, driving, stationary)
- Mental health predictor
- Behavioral pattern analysis

✅ **Interactive Dashboard**
- Real-time GPS map
- Mental health trends
- Movement analytics
- Data upload interface

✅ **Jupyter Notebooks**
- Data exploration
- Model training
- Visualizations

✅ **Documentation**
- README.md - Project overview
- SETUP.md - Detailed setup instructions
- DOCUMENTATION.md - Technical documentation
- QUICKSTART.md - This file!

## Next Steps

### Explore the Code

```
backend/
├── main.py              # API entry point
├── api/                 # REST endpoints
│   ├── gps_routes.py
│   ├── environmental_routes.py
│   └── prediction_routes.py
├── models/              # ML models
│   ├── movement_classifier.py
│   └── mental_health_predictor.py
└── database/            # Database models
    └── models.py

frontend/src/
├── App.js               # Main app
├── components/          # React components
│   ├── Dashboard.js
│   ├── GPSTracker.js
│   ├── Analytics.js
│   └── DataUpload.js
└── services/
    └── api.js           # API client

notebooks/
├── 1_data_exploration.ipynb
├── 2_model_training.ipynb
└── 3_visualization_demo.ipynb
```

### Customize

1. **Add API Keys** (optional):
   ```bash
   cd backend
   copy .env.example .env
   # Edit .env with your API keys
   ```

2. **Modify Models**: Edit `backend/models/` files

3. **Update UI**: Edit `frontend/src/components/` files

4. **Add Features**: Extend API in `backend/api/` files

## Common Tasks

### View API Documentation
```
http://localhost:8000/docs
```

### Reset Database
```bash
rm backend/gps_mental_health.db
python -c "from backend.database.db_setup import init_db; init_db()"
```

### Run Jupyter Notebooks
```bash
jupyter notebook
```

### Build Frontend for Production
```bash
cd frontend
npm run build
```

### Run Tests
```bash
pytest tests/
```

## Support

- Check SETUP.md for detailed instructions
- Review DOCUMENTATION.md for technical details
- See API docs at /docs endpoint
- Check application logs for errors

## Success Indicators

✅ Backend running on port 8000
✅ Frontend running on port 3000
✅ Can upload CSV file
✅ Can see GPS data on map
✅ Can run predictions
✅ Can view dashboard

If all checks pass, you're ready to go!

## Time Estimate

- Setup: ~5 minutes
- Generate sample data: ~2 minutes
- Upload and test: ~3 minutes
- **Total: ~10 minutes**

## Resources

- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Frontend**: http://localhost:3000
- **Project GitHub**: [Your repo URL]

---

Happy coding! 🚀

For detailed setup instructions, see [SETUP.md](SETUP.md)
