"""
Problem: 389A - Fox and Number Game
Rating: 1000
Link: https://codeforces.com/problemset/problem/389/A

Idea:
The operation of subtracting the smaller number from the larger
eventually reduces both numbers to their GCD.

By repeatedly applying this operation, all elements can be
reduced to the GCD of the entire array.

Therefore, the minimum possible sum is n multiplied by
the GCD of all elements.
"""

from math import gcd
n = int(input())
a = list(map(int, input().split()))
g = a[0]
for x in a[1:]:
    g = gcd(g, x)
print(n * g)
