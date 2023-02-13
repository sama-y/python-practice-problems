# Complete the gear_for_day function which returns a list of
# gear needed for the day given certain criteria.
#   * If the day is not sunny and it is a workday, the list
#     needs to contain "umbrella"
#   * If it is a workday, the list needs to contain "laptop"
#   * If it is not a workday, the list needs to contain
#     "surfboard"

# wait did i do this right? lol....
# would i print in line 18?
# if not, when would it be nessesary? when it's in the requirements?

def gear_for_day(is_workday, is_sunny):
    if not is_sunny and is_workday:
        return "umbrella"
    elif is_workday:
        return "laptop"
    elif not is_workday:
        return "surfboard"
