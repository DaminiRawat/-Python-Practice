def price_stats(prices):
    if not prices:
        raise ValueError("Price list can not be empty")
    highest = max(prices)
    lowest = min(prices)
    average = round(sum(prices)/len(prices),2)
    return highest, lowest, average

prices=[70.5, 72.1, 68.9, 75.3, 71.0]
highest, lowest, average = price_stats(prices)
print("Highest:", highest)
print("lowest:", lowest)
print("Average:", average)
