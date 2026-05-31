# Pipeline Stability Streak

Determine the longest streak of days where all employees showed up for work.

You are part of a development team managing `m` microservices. Every day, the system reports whether each service passed (`Y`) or failed (`N`) its health checks.

Find the longest streak of consecutive days during which all services passed their checks.

## Example 1

Input: `m = 3` microservices, `n = 5` days of data, `data = ["YYY", "YYY", "YNN", "YYN", "YYN"]`

Output: `2`

Explanation:

- Days 1 and 2: All microservices passed (`"YYY", "YYY"`)
- Day 3: Only microservice 0 passed (`"YNN"`)
- Days 4 and 5: microservices 0 and 1 passed (`"YYN", "YYN"`)

## Example 2

Input: `m = 2` microservices, `n = 2` days of data, `data = ["YN", "NN"]`

Output: `0`

Explanation: Neither day had all passing health checks.

## Constraints

- `1 <= m <= 10`
- `1 <= n <= 10^5`
- Each `data[i][j]` is either `Y` or `N`.

## Test Case Input Format

The first line contains an integer, `m`, the number of microservices.

The next line contains an integer, `n`, the number of days reported.

Each of the next `n` lines contains a string of length `m` describing `data[i]`.
