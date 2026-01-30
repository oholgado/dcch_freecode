def flatten(arr):
    
    flat_array = []

    for item in arr:
        if isinstance(item, list):
            flat_array.extend(flatten(item)

    return arr
