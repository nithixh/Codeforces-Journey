"""
Problem: 114A - Cifera
Rating: 1000
Link: https://codeforces.com/problemset/problem/114/A

Idea:
We need to check whether l is an exact power of k.

Repeatedly divide l by k while it is divisible by k.
Count the number of divisions.

If l becomes 1, then the original number was a power
of k, and its importance is count - 1.

Otherwise, print NO.
"""

k = int(input())
l = int(input())
count = 0
while l % k == 0:
    l //= k
    count += 1
if l == 1:
    print("YES")
    print(count - 1)
else:
    print("NO")
