"""
Problem: 385A - Bear and Raspberry
Rating: 1000
Link: https://codeforces.com/problemset/problem/385/A

Idea:
On day i, the bear sells the borrowed barrel for x[i].
On day i+1, he buys another barrel for x[i+1] and returns
the borrowed barrel along with c kilograms of raspberry.

Profit = x[i] - x[i+1] - c

Try every pair of consecutive days and find the maximum
profit. The bear can choose not to execute the plan, so
the answer cannot be negative.
"""

n, c = map(int, input().split())
x = list(map(int, input().split()))
ans = 0
for i in range(n - 1):
    profit = x[i] - x[i + 1] - c
    ans = max(ans, profit)
print(ans)
