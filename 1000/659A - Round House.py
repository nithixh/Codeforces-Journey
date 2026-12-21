"""
Problem: 659A - Round House
Rating: 1000
Link: https://codeforces.com/problemset/problem/659/A

Idea:
The building has n entrances arranged in a circle.

If b is positive, move clockwise.
If b is negative, move counterclockwise.

Use modulo n to handle circular movement and ensure
the final entrance is between 1 and n.

Formula:
    ans = (a - 1 + b) % n + 1
"""

n, a, b = map(int, input().split())
ans = (a - 1 + b) % n + 1
print(ans)
