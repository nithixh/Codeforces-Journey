"""
Problem: 137B - Permutation
Rating: 1000
Link: https://codeforces.com/problemset/problem/137/B

Idea:
A permutation of size n must contain every number from 1 to n
exactly once.

Count how many distinct numbers from 1 to n are already present.
Every missing number requires one replacement.

Therefore, the minimum number of changes is:
n - (number of distinct valid numbers).
"""

n = int(input())
a = list(map(int, input().split()))
present = set()
for x in a:
    if 1 <= x <= n:
        present.add(x)
print(n - len(present))
