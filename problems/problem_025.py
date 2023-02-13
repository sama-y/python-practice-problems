# Complete the calculate_sum function which accepts
# a list of numerical values and returns the sum of
# the numbers.
#
# If the list of values is empty, the function should
# return None
#

def calculate_sum(values):
    if len(values) == 0:
        return None
    sum = 0
    for numbers in values:
        sum = sum + numbers
    return sum

    print(calculate_sum([1, 3, 5, 6]))
