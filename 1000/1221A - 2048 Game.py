"""
Problem: 1221A - 2048 Game
Rating: 1000
Link: https://codeforces.com/problemset/problem/1221/A

Idea:
We need to obtain the number 2048 by combining equal
powers of two.

Numbers greater than 2048 cannot be used, so ignore them.

Since all remaining numbers are powers of two, if their
sum is at least 2048, we can combine them to obtain 2048.

Therefore, check whether the sum of all elements <= 2048
is at least 2048.
"""

q = int(input())
for _ in range(q):
    n = int(input())
    a = list(map(int, input().split()))
    total = sum(x for x in a if x <= 2048)
    print("YES" if total >= 2048 else "NO")
