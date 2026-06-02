# Complete the 'findMaximumStreak' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER m
#  2. STRING_ARRAY data


def findMaximumStreak(m, data):
    max_streak = 0
    current_streak = 0

    for day in data:
        is_day_streak = True
        for char in day:
            if char != "Y":
                is_day_streak = False
                break

        if is_day_streak:
            current_streak += 1
            if current_streak > max_streak:
                max_streak = current_streak

    return max_streak


EXAMPLE_TEST_CASES = [
    {
        "name": "Example 1",
        "m": 3,
        "data": ["YYY", "YYY", "YNN", "YYN", "YYN"],
        "expected": 2,
    },
    {
        "name": "Example 2",
        "m": 2,
        "data": ["YN", "NN"],
        "expected": 0,
    },
]
