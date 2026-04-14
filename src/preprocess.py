"""
Data preprocessing utilities
"""

import pandas as pd


def load_data(path):
    """Load CSV data from `path`."""
    return pd.read_csv(path)
