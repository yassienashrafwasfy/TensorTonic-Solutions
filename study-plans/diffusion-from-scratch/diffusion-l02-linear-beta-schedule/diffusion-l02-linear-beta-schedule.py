import numpy as np

def linear_beta_schedule(num_steps: int, beta_start: float, beta_end: float) -> dict:
    """
    Returns a dict with float64 arrays "betas", "alphas" and "alpha_bars", each of shape (num_steps,).
    """
    beta_start = np.asarray(beta_start); beta_end = np.asarray(beta_end)
    betas = np.linspace(beta_start,beta_end,num=num_steps)
    alpha = 1 - betas
    alpha_bar = np.cumprod(alpha)
    return {"betas":betas,"alphas":alpha,"alpha_bars":alpha_bar}
