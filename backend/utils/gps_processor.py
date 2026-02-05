"""
GPS Processor for backend
"""

import sys
import os

# Add parent directory to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from data_pipeline.gps_integration.gps_processor import GPSProcessor

# Re-export for convenience
__all__ = ['GPSProcessor']
