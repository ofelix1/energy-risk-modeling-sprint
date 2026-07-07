import numpy as np


def check_close(name, actual, expected, tol=1e-6):
    assert np.isclose(actual, expected, atol=tol, rtol=tol), f"{name}: expected {expected}, got {actual}"


def check_array_close(name, actual, expected, tol=1e-6):
    assert np.allclose(actual, expected, atol=tol, rtol=tol, equal_nan=True), f"{name}: values do not match expected output"


def check_columns(df, expected_columns):
    missing = [col for col in expected_columns if col not in df.columns]
    assert not missing, f"Missing columns: {missing}"
