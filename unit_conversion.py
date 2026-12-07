CONVERSIONS = {
    ("barrels", "liters"): 158.987294928,
    ("mmbtu", "mwh"): 0.29307107,
    ("therms", "kwh"): 29.307107,
}
# KEY POINT: The dictionary keys are lowercase on purpose.
# The function must turn user input into lowercase so it can match these keys.


def convert(value, from_unit, to_unit):

    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()
    # KEY POINT: .strip() removes extra SPACES at the start and end of a string.
    #   "  MMBtu " -> "MMBtu"
    # KEY POINT: .lower() changes ALL letters to lowercase.
    #   "MMBtu" -> "mmbtu"
    # KEY POINT: They are chained: .strip() runs first, then .lower() runs on the result.
    #   "  MMBtu " -> "MMBtu" -> "mmbtu"
    # KEY POINT: Why needed here? Python treats "MMBtu", "mmbtu", and " mmbtu " as 3
    #   DIFFERENT strings. Without cleaning, the lookup in CONVERSIONS would fail
    #   even though the user typed a correct unit.
    # KEY POINT: Real data (Excel files, user input) often has stray spaces and mixed
    #   capitals, so this cleanup is a standard first step.

    if from_unit == to_unit:
        return value
    # KEY POINT: Same unit on both sides, so no conversion is needed.

    if (from_unit, to_unit) in CONVERSIONS:
        return value * CONVERSIONS[(from_unit, to_unit)]
    # KEY POINT: Pair found exactly as stored (e.g. barrels -> liters): MULTIPLY.

    if (to_unit, from_unit) in CONVERSIONS:
        return value / CONVERSIONS[(to_unit, from_unit)]
    # KEY POINT: Pair found in reverse (e.g. liters -> barrels): DIVIDE by the same factor.

    raise ValueError(f"Cannot convert from {from_unit} to {to_unit}")
    # KEY POINT: Unknown or mismatched units (e.g. barrels -> kWh) stop with a clear error
    #   instead of silently returning None.


print(convert(1, "  MMBtu ", "MWh"))
# KEY POINT: Messy input still works because of strip() and lower().
# Output: 0.29307107
