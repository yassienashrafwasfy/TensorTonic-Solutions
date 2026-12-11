import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X_c = X - np.mean(X,axis=0)
    cov = (np.transpose(X_c) @ X_c)/(len(X)-1)
    return cov