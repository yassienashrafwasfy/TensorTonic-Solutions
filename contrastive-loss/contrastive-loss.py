import numpy as np

def contrastive_loss(a: list, b: list, y: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    a = np.asarray(a);b = np.asarray(b); y = np.asarray(y)
    d = np.linalg.norm(a - b, axis=-1)
    pair_loss = y * d**2 + (1 - y) * np.maximum(0, margin - d)**2
    if reduction == "mean":
        pair_loss = float(np.mean(pair_loss))
    else:
        pair_loss = float(np.sum(pair_loss))
    return pair_loss