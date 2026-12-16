def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    hash_map = {}

    for index,item in enumerate(ordering):
        hash_map[item] = index
    
    return [hash_map[x] for x in values]