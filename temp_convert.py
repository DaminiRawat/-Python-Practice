def convert_temperature(value, from_unit, to_unit):
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    aliases = {"c": "celsius", "f": "fahrenheit"}
    from_unit = aliases.get(from_unit, from_unit)
    to_unit = aliases.get(to_unit, to_unit)

    if from_unit == to_unit:
        return value

    if from_unit not in ("celsius", "fahrenheit") or to_unit not in ("celsius", "fahrenheit"):
        raise ValueError("Units must be 'celsius' or 'fahrenheit'")

    if from_unit == "celsius" and to_unit == "fahrenheit":
        return value * 9 / 5 + 32
    else:
        return (value - 32) * 5 / 9
print(convert_temprature(100, "celsius", "fahrenheit"))
print(convert_temprature(32, "f", "c"))
print(convert_temprature(37,"c", "fahrenheit"))
