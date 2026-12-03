"""
Problem: 804A - Find Amir
Rating: 1000
Link: https://codeforces.com/problemset/problem/804/A

Idea:
The ticket cost between schools i and j is:
    (i + j) % (n + 1)

A ticket costs 0 when i + j = n + 1.
So, we can pair schools:
    (1, n), (2, n-1), (3, n-2), ...

Travel within each pair is free.

The minimum cost to connect consecutive pairs is 1.
If n is odd, the middle school also needs to be connected
at a cost of 1.

Thus, the minimum total cost is:
    (n - 1) // 2
"""

n = int(input())
print((n - 1) // 2)
