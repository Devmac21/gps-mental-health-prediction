# Tests

Unit tests and integration tests for the GPS Mental Health Prediction System.

## Structure

```
tests/
├── test_backend/          # Backend API tests
├── test_models/           # ML model tests
├── test_data_pipeline/    # Data pipeline tests
└── test_integration/      # Integration tests
```

## Running Tests

### All Tests
```bash
pytest
```

### Specific Test File
```bash
pytest tests/test_backend/test_api.py
```

### With Coverage
```bash
pytest --cov=backend --cov-report=html
```

## Test Structure

### Backend Tests
- API endpoint testing
- Database operations
- Error handling
- Input validation

### Model Tests
- Feature extraction
- Prediction accuracy
- Model loading/saving
- Edge cases

### Data Pipeline Tests
- GPS data processing
- Environmental data fetching
- Feature engineering
- Data validation

### Integration Tests
- End-to-end workflows
- API + Database + Models
- Real data scenarios

## Example Test

```python
import pytest
from backend.models.movement_classifier import MovementClassifier

def test_movement_classifier():
    classifier = MovementClassifier()
    
    # Test stationary classification
    result = classifier.classify_by_speed(0.3)
    assert result['type'] == 'stationary'
    assert result['confidence'] > 0.6
    
    # Test walking classification
    result = classifier.classify_by_speed(1.5)
    assert result['type'] == 'walking'
```

## Test Requirements

Install test dependencies:
```bash
pip install pytest pytest-cov pytest-asyncio
```

## Coverage Goals

- Backend API: 80%+
- Models: 70%+
- Data Pipeline: 75%+
- Overall: 75%+

## CI/CD

Tests run automatically on:
- Pull requests
- Push to main branch
- Before deployment

## Notes

- Write tests for new features
- Maintain test coverage
- Use fixtures for common setup
- Mock external API calls
- Test edge cases and error conditions
