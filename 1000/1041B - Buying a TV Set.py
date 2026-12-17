"""
Problem: 1041B - Buying a TV Set
Rating: 1000
Link: https://codeforces.com/problemset/problem/1041/B

Idea:
The screen dimensions must satisfy w / h = x / y.

First, reduce the aspect ratio x:y to its simplest form
using their GCD.

Let:
    x = x // gcd(x, y)
    y = y // gcd(x, y)

Every valid screen size must then be:
    w = k * x
    h = k * y

To satisfy the maximum width and height constraints:
    k <= a // x
    k <= b // y

Therefore, the maximum possible k is the minimum
of these two values.
"""

import math
a, b, x, y = map(int, input().split())
g = math.gcd(x, y)
x //= g
y //= g
ans = min(a // x, b // y)
print(ans)
