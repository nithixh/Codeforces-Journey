"""
Problem: 1260A - Heating
Rating: 1000
Link: https://codeforces.com/problemset/problem/1260/A

Idea:
To minimize the total cost, distribute the required sections
as equally as possible among the radiators.

Use at most c radiators, but we cannot use more radiators
than the total number of sections.

Divide sum by the number of radiators:
- q = sum // k
- r = sum % k

Then r radiators will have q+1 sections, and the remaining
k-r radiators will have q sections.

Calculate the sum of their squared costs.
"""

t = int(input())
for _ in range(t):
    c, s = map(int, input().split())
    k = min(c, s)
    q, r = divmod(s, k)
    ans = (k - r) * q ** 2 + r * (q + 1) ** 2
    print(ans)
