# Setup Instructions

This guide will help you set up and run the GPS-Based Mental Health Prediction System.

## Prerequisites

- Python 3.8 or higher
- Node.js 16+ and npm
- Git (for version control)
- 4GB+ RAM recommended

## Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Assignment
```

### 2. Backend Setup

#### Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Configure Environment Variables

Create a `.env` file in the `backend` directory:

```bash
cd backend
copy .env.example .env  # Windows
# or
cp .env.example .env    # Linux/Mac
```

Edit the `.env` file and add your API keys:

```
# Optional: Get free API keys from:
# OpenWeatherMap: https://openweathermap.org/api
# OpenAQ: https://openaq.org/

OPENWEATHER_API_KEY=your_key_here
OPENAQ_API_KEY=your_key_here
```

**Note:** The system works in demo mode without API keys, using synthetic environmental data.

#### Initialize Database

```bash
cd backend
python -c "from database.db_setup import init_db; init_db()"
```

### 3. Frontend Setup

#### Install Node Dependencies

```bash
cd frontend
npm install
```

If you encounter any errors, try:

```bash
npm install --legacy-peer-deps
```

### 4. Verify Installation

Run a quick test to ensure everything is installed:

```bash
# Test Python imports
python -c "import pandas; import numpy; import sklearn; import fastapi; print('Backend dependencies OK')"

# Test Node installation
cd frontend
npm list react
```

## Running the Application

### Start Backend Server

```bash
# From project root, with virtual environment activated
cd backend
python main.py
```

The API will be available at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### Start Frontend Development Server

In a new terminal:

```bash
cd frontend
npm start
```

The dashboard will open in your browser at: `http://localhost:3000`

## Using Jupyter Notebooks

### Start Jupyter

```bash
# With virtual environment activated
jupyter notebook
```

### Available Notebooks

1. **1_data_exploration.ipynb** - GPS data analysis and feature extraction
2. **2_model_training.ipynb** - Movement classification model training
3. **3_visualization_demo.ipynb** - Interactive visualizations and insights

### Running Notebooks

1. Navigate to the `notebooks/` directory in Jupyter
2. Open any notebook
3. Run cells sequentially (Shift+Enter)
4. Generated data will be saved to `data/processed/`

## Testing the System

### 1. Generate Sample Data

Run the first Jupyter notebook to generate sample GPS data:

```bash
jupyter notebook notebooks/1_data_exploration.ipynb
```

Execute all cells to generate `sample_gps_data.csv`

### 2. Upload Data via Dashboard

1. Open the dashboard at `http://localhost:3000`
2. Go to "Data Upload" tab
3. Click "Download Sample CSV" or use the generated file
4. Upload the CSV file
5. Navigate to other tabs to view analysis

### 3. Test API Endpoints

Visit `http://localhost:8000/docs` to test API endpoints interactively.

Example API calls:

```python
import requests

# Health check
response = requests.get('http://localhost:8000/health')
print(response.json())

# Upload GPS data
files = {'file': open('sample_gps_data.csv', 'rb')}
response = requests.post(
    'http://localhost:8000/api/gps/upload?user_id=test_user',
    files=files
)
print(response.json())
```

## Project Structure

```
Assignment/
├── backend/                # FastAPI backend
│   ├── api/               # API routes
│   ├── models/            # ML models
│   ├── database/          # Database models
│   └── main.py            # Application entry point
├── frontend/              # React dashboard
│   ├── src/
│   │   ├── components/   # React components
│   │   └── services/     # API services
│   └── package.json
├── data_pipeline/         # Data processing
│   ├── gps_integration/
│   └── environmental/
├── ml_models/            # Machine learning models
├── notebooks/            # Jupyter notebooks
├── data/                 # Data storage
│   ├── raw/
│   └── processed/
└── requirements.txt      # Python dependencies
```

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Import errors:**
```bash
pip install -r requirements.txt --upgrade
```

**Database errors:**
```bash
# Delete and recreate database
rm backend/gps_mental_health.db
python -c "from backend.database.db_setup import init_db; init_db()"
```

### Frontend Issues

**Module not found:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**Build errors:**
```bash
npm install --legacy-peer-deps
```

**Port 3000 in use:**
```bash
# Set different port
set PORT=3001  # Windows
export PORT=3001  # Linux/Mac
npm start
```

### Jupyter Issues

**Kernel not found:**
```bash
python -m ipykernel install --user --name=venv
```

**Import errors in notebooks:**
```python
import sys
sys.path.append('..')
```

## API Keys (Optional)

For production use with real environmental data:

### OpenWeatherMap API
1. Sign up at https://openweathermap.org/api
2. Get free API key (1000 calls/day)
3. Add to `.env`: `OPENWEATHER_API_KEY=your_key`

### OpenAQ API
1. Visit https://openaq.org/
2. API is free, no key required for basic use
3. For higher limits, request API key

**Note:** System works without API keys in demo mode.

## Development

### Run Tests

```bash
# Backend tests
pytest tests/

# Frontend tests
cd frontend
npm test
```

### Code Formatting

```bash
# Python
black backend/
flake8 backend/

# JavaScript
cd frontend
npm run lint
```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment instructions.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review API documentation at `/docs`
3. Check GitHub issues (if applicable)

## Next Steps

1. ✅ Complete installation steps above
2. ✅ Run Jupyter notebooks to generate sample data
3. ✅ Start backend and frontend servers
4. ✅ Upload sample GPS data
5. ✅ Explore dashboard visualizations
6. ✅ Test movement prediction
7. ✅ Test mental health prediction

Congratulations! Your GPS Mental Health Prediction System is ready to use.
