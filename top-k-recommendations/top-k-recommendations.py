def top_k_recommendations(scores: list, rated_indices: list, k: int) -> list:
    """
    Returns the highest-scoring unrated item indices.
    """
    # Write code here
    filtered = [(s, i) for i, s in enumerate(scores)
                if i not in rated_indices]
    
    sorted_tuple = sorted(
        filtered,
        key=lambda x: x[0],
        reverse=True
    )[:k]
    
    finale = [x[1] for x in sorted_tuple]
    
    return finale
    