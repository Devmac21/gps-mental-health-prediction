"""
Tests for Movement Classifier
"""

import pytest
from backend.models.movement_classifier import MovementClassifier

@pytest.fixture
def classifier():
    """Create classifier instance"""
    return MovementClassifier()

def test_classify_stationary(classifier):
    """Test stationary classification"""
    result = classifier.classify_by_speed(0.3)
    assert result['type'] == 'stationary'
    assert 0 <= result['confidence'] <= 1

def test_classify_walking(classifier):
    """Test walking classification"""
    result = classifier.classify_by_speed(1.5)
    assert result['type'] == 'walking'
    assert 0 <= result['confidence'] <= 1

def test_classify_running(classifier):
    """Test running classification"""
    result = classifier.classify_by_speed(3.5)
    assert result['type'] == 'running'
    assert 0 <= result['confidence'] <= 1

def test_classify_driving(classifier):
    """Test driving classification"""
    result = classifier.classify_by_speed(10.0)
    assert result['type'] == 'driving'
    assert 0 <= result['confidence'] <= 1

def test_speed_thresholds(classifier):
    """Test speed threshold boundaries"""
    # Test boundary cases
    assert classifier.classify_by_speed(0.0)['type'] == 'stationary'
    assert classifier.classify_by_speed(0.5)['type'] == 'walking'
    assert classifier.classify_by_speed(2.5)['type'] == 'running'
    assert classifier.classify_by_speed(5.0)['type'] == 'driving'
