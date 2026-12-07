# PROBLEM: Write a function that reads a list of dictionaries (plant records)
# and returns the unique keys across all records.


def get_unique_keys(records):
    # records = a list of dictionaries, e.g. [{"name": "A"}, {"fuel": "gas"}]

    unique_keys = set()
    # set() creates an empty SET. A set never keeps duplicates,
    #   so adding "name" twice stores it only once.
    # A set has no fixed order, so it may print in a random-looking order.
    # Note: {} makes an empty DICTIONARY, not a set, so use set() for an empty set.

    for record in records:
        # record = one dictionary at a time, e.g. {"name": "Plant A", "fuel": "gas"}

        if not isinstance(record, dict):
            continue
        # isinstance(record, dict) asks: "Is this item a dictionary?" (True/False)
        # "continue" means: skip the rest of this loop round and jump to the next item.
        #   Here it skips bad items (like a string) so the function does not crash.

        unique_keys.update(record.keys())
        # record.keys() gives all key names of ONE dictionary.
        #   {"name": "Plant A", "fuel": "gas"}.keys() -> "name", "fuel"
        # set.update(...) adds MANY items to a set at once (like list.extend()).
        #   Keys already in the set are ignored, which removes duplicates automatically.

    return sorted(unique_keys)
    # sorted(...) returns a new LIST in alphabetical order from the unordered set.
    # "return" hands the result back so you can store it in a variable.


plants = [
    {"name": "Plant A", "capacity_mw": 500, "fuel": "gas"},
    {"name": "Plant B", "capacity_mw": 300, "owner": "XYZ Corp"},
    {"name": "Plant C", "fuel": "coal", "year_built": 1985},
]
# A list [ ] holding 3 dictionaries { }.
# The records do not all have the same keys, which is common in real, messy data.

result = get_unique_keys(plants)
# Call the function AND catch the returned list in the variable "result".

print(result)
# Output: ['capacity_mw', 'fuel', 'name', 'owner', 'year_built']
