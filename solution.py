# Complete the 'findMaximumStreak' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER m
#  2. STRING_ARRAY data


def findMaximumStreak(m, data):
    """
    Find the maximum consecutive streak where at least m pipelines are stable.
    Each string in data represents a day, with 'Y' meaning stable and 'N' meaning unstable.
    """
    max_streak = 0
    current_streak = 0

    for day in data:
        stable_count = day.count("Y")
        if stable_count >= m:
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        else:
            current_streak = 0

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
