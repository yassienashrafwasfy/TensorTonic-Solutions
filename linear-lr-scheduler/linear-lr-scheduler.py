def linear_lr(step: int, total_steps: int, initial_lr: float, final_lr: float = 0.0, warmup_steps: int = 0) -> float:
    """
    Returns the learning rate as a float.
    """
    # Write code here
    if step < warmup_steps:
        return float(initial_lr* (step/warmup_steps))
    if warmup_steps<= step <total_steps:
        return float(initial_lr + (step-warmup_steps)/(total_steps-warmup_steps)*(final_lr-initial_lr))
    if total_steps<=step:
        return float(final_lr)
        