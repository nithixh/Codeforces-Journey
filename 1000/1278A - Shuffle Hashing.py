"""
Problem: 1278A - Shuffle Hashing
Rating: 1000
Link: https://codeforces.com/problemset/problem/1278/A

Idea:
The password p must appear as a permutation of its characters
in some contiguous substring of h.

Check every substring of h having the same length as p.
If the sorted substring equals the sorted password, print YES.

If no such substring exists, print NO.
"""

t = int(input())
for _ in range(t):
    p = input()
    h = input()
    m = len(p)
    p = sorted(p)
    found = False
    for i in range(len(h) - m + 1):
        if sorted(h[i:i + m]) == p:
            found = True
            break
    print("YES" if found else "NO")
