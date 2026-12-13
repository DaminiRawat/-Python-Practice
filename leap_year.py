#leap year is a year with 366 days i.e. it is divisible by 4 and 400 and not by 100
def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False

print(is_leap_year(2026))
Print(is_leap_year(2020))

