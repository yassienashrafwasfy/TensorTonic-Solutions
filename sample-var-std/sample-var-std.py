import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.asarray(x,dtype="float64")
    mean = np.sum(x)/len(x);var = (1/(len(x)-1))* np.sum((x - mean)**2) 
    var = var.astype(np.float64)
    std = np.sqrt(var)
    return {"variance":var,"standard_deviation":std}