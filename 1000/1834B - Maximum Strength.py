"""
Problem: 1834B - Maximum Strength
Rating: 1000
Link: https://codeforces.com/problemset/problem/1834/B

Idea:
Pad L with leading zeros so that both numbers have equal length.

Find the first position where L and R have different digits.
All digits before this position must be equal.

At the first differing position, the maximum difference is
abs(R[i] - L[i]).

For every remaining position, we can make the digit difference
9 by choosing suitable numbers within the range.

Therefore:
Answer = abs(R[i] - L[i]) + 9 * (remaining digits)

If L == R, the answer is 0.
"""

t = int(input())
for _ in range(t):
    l, r = input().split()
    n = max(len(l), len(r))
    l = l.zfill(n)
    r = r.zfill(n)
    ans = 0
    for i in range(n):
        if l[i] != r[i]:
            ans = abs(int(r[i]) - int(l[i])) + 9 * (n - i - 1)
            break
    print(ans)
