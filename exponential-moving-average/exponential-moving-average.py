def exponential_moving_average(values: list, alpha: float) -> list:
    """
    Returns the exponential moving average at every position.
    """
    # Write code here
    ema = [values[0]]
    for value in values[1:]:
        ema.append(alpha * value + (1-alpha) * ema[-1])
    return ema 