# Complete the is_divisible_by_5 function to return the
# word "buzz" if the value in the number parameter is
# divisible by 5. Otherwise, just return the number.

# Do some planning in ./planning.md

# Write out some pseudocode before trying to solve the
# problem to get a good feel for how to solve it.

from problems.problem_010 import is_divisible_by_3


def is_divisible_by_5(number):
    if number % 5 == 0:
        return "buzz"
    else:
        return number


result = is_divisible_by_3(6)
print(result)
