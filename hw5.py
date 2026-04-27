'''Addison Price, Homework 5: Decision Control
Accepts a date in the form "month/day/year" and prints whether or not the date is valid'''

def is_valid_date(day, month, year):
    '''Checks to see if a date input is valid.
    Takes as input an integer day, month, year and returns a boolean (true or false)
    reflecting a valid or invalid date, respectively.'''

    # Check that the month is between 1 and 12
    if month < 1 or month > 12:
        return False

    # Check that the day is at least 1
    if day < 1:
        return False

    # months with 30 days are April, June, September, November
    if month == 4 or month == 6 or month == 9 or month == 11:
        return day <= 30  # valid only if day is 30 or less

    # handles february separately because of leap years
    if month == 2:
        if is_leap_year(year):
            return day <= 29  # leap year has up to 29 days
        else:
            return day <= 28  # non leap year has up to 28 days

    # All other months have 31 days
    return day <= 31

def is_leap_year(year):
    '''Calculates whether or not the given year is a leap year.
    Takes an integer year as the input and returns a boolean (true or false) reflecting
    a leap or non-leap year, respectively.'''
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def main():
    date = input("Please enter a date (mm/dd/yyyy): ")
    splitDate = date.split("/")
    month = int(splitDate[0])
    day = int(splitDate[1])
    year = int(splitDate[2])
    if is_valid_date(day, month, year):
        print(date, "is valid")
    else:
        print(date, "is not valid")
main()