"""
Problem: 1199A - City Day
Rating: 1000
Link: https://codeforces.com/problemset/problem/1199/A

Idea:
Find the earliest day i such that its rainfall is smaller
than the rainfall on the previous x days and the next y days.

Check each day from left to right.
Ignore days outside the summer (valid array indices).

Since x and y are at most 7, checking each day is efficient.
"""

n, x, y = map(int, input().split())
a = list(map(int, input().split()))
for i in range(n):
    valid = True
    for j in range(max(0, i - x), i):
        if a[j] < a[i]:
            valid = False
            break
    if valid:
        for j in range(i + 1, min(n, i + y + 1)):
            if a[j] < a[i]:
                valid = False
                break
    if valid:
        print(i + 1)
        break
