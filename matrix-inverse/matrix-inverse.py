import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    det = np.linalg.det(A)
    if det == 0:
        return None
    else:
        return np.linalg.inv(A)
