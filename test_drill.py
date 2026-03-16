"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    # Create a pd.Series with at least one NaN value
    s = pd.Series([10, 20, np.nan, 40])
    # Call clean_column() on it
    result = clean_column(s)
    # Assert no NaN values remain in the result
    assert result.isna().sum() == 0
    # Assert the NaN was filled with the correct median value
    assert result.iloc[2] == 20
    pass


def test_compute_revenue():
    # Create two small pd.Series (quantity and price)
    quantity = pd.Series([2, 3, 4])
    price = pd.Series([10, 5, 2])
    # Call compute_revenue() on them
    result = compute_revenue(quantity, price)
    # Assert the result matches the expected element-wise product
    expected = pd.Series([20, 15, 8])
    assert result.equals(expected)
    pass
