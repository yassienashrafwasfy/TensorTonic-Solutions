import numpy as np

def triplet_loss(anchor: list, positive: list, negative: list, margin: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    anchor = np.asarray(anchor); positive = np.asarray(positive);negative = np.asarray(negative)
    def euc_distance(x,y):
        return np.sum(np.square(x-y),axis=-1)
    triplet_loss = float(np.mean(np.maximum(0,(euc_distance(anchor,positive) - euc_distance(anchor,negative) + margin))))
    return  triplet_loss