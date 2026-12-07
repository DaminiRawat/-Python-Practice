def flatten(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


assets = ["Well-1", ["Well-2", "Well-3", ["Well-4", ["Well-5"]]], "Well-6"]
print(flatten(assets))
