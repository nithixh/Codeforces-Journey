"""
Problem: 2256B - Domino Tiles
Rating: 1000
Link: https://codeforces.com/problemset/problem/2256/B

Idea:
The weights of two consecutive dominoes are:
s[i] + s[i+1] and s[i+1] + s[i+2].

For these weights to be different, s[i] must be different
from s[i+2].

Therefore, characters at positions with the same parity
must alternate between 0 and 1.

Process odd and even positions independently using DP:
- dp0 = ways ending with 0
- dp1 = ways ending with 1

Multiply the answers for both groups.
Take the result modulo 998244353.
"""

MOD = 998244353
def count_ways(chars):
    dp0 = 1 if chars[0] in "0?" else 0
    dp1 = 1 if chars[0] in "1?" else 0
    for ch in chars[1:]:
        new0 = dp1 if ch in "0?" else 0
        new1 = dp0 if ch in "1?" else 0
        dp0, dp1 = new0, new1
    return (dp0 + dp1) % MOD
  
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    odd = count_ways(s[::2])
    even = count_ways(s[1::2])
    print((odd * even) % MOD)
