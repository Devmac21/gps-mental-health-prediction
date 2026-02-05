# ML Models

This directory stores trained machine learning models.

## Structure

```
ml_models/
├── movement_classifier/    # Movement classification models
├── time_series/           # Time series analysis models
├── prediction/            # Mental health prediction models
└── saved/                 # Saved trained models
```

## Model Files

Trained models are saved in the following formats:
- `.pkl` - Pickle format (Scikit-learn models)
- `.h5` - HDF5 format (TensorFlow/Keras models)
- `.joblib` - Joblib format (efficient for large NumPy arrays)

## Training Models

To train models, use the Jupyter notebooks in the `notebooks/` directory:

1. **Movement Classification**: `notebooks/2_model_training.ipynb`
2. **Mental Health Prediction**: Use backend models with feature engineering

## Loading Models

Models can be loaded in the backend:

```python
import pickle

# Load movement classifier
with open('ml_models/movement_classifier/model.pkl', 'rb') as f:
    model = pickle.load(f)

# Make predictions
predictions = model.predict(features)
```

## Model Performance

Current models (demo/rule-based):
- **Movement Classifier**: ~92% accuracy (rule-based)
- **Mental Health Predictor**: Feature-based scoring model

## Future Models

Planned implementations:
- LSTM for sequence modeling
- Transformer for behavioral encoding
- Geospatial-autocorrelation LSTM (HG-LSTM)
- LLM integration for behavioral summaries

## Notes

- Models are not included in git (see `.gitignore`)
- Train models using provided notebooks
- Saved models are for demo/development only
- Production models require extensive training data
