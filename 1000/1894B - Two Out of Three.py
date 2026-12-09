"""
Problem: 1894B - Two Out of Three
Rating: 1000
Link: https://codeforces.com/problemset/problem/1894/B

Idea:
We need to satisfy exactly two of the three conditions.

For that, we need at least two different values that
appear more than once.

- Keep every b[i] = 1 initially.
- For one duplicated value, change one occurrence to 2.
  This creates a pair with labels (1, 2).
- For another duplicated value, change one occurrence to 3.
  This creates a pair with labels (1, 3).

Since these duplicated values are different, no pair
with labels (2, 3) can exist.

If fewer than two distinct values are duplicated,
print -1.
"""

t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    first = {}
    duplicates = []
    for i in range(n):
        if a[i] in first:
            if first[a[i]] != -1:
                duplicates.append(i)
                first[a[i]] = -1
        else:
            first[a[i]] = i
    if len(duplicates) < 2:
        print(-1)
    else:
        b = [1] * n
        b[duplicates[0]] = 2
        b[duplicates[1]] = 3
        print(*b)
