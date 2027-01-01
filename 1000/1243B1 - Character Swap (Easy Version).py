"""
Problem: 1243B1 - Character Swap (Easy Version)
Rating: 1000
Link: https://codeforces.com/problemset/problem/1243/B1

Idea:
Find all positions where the two strings differ.

Since exactly one swap is allowed, there must be exactly
two mismatching positions.

Let these positions be i and j.

Swapping s[i] and t[j] makes the strings equal if:
1. s[i] == s[j]
2. t[i] == t[j]

If both conditions hold, print Yes. Otherwise, print No.
"""

k = int(input())
for _ in range(k):
    n = int(input())
    s = input()
    t = input()
    diff = []
    for i in range(n):
        if s[i] != t[i]:
            diff.append(i)
    if (len(diff) == 2 and
        s[diff[0]] == s[diff[1]] and
        t[diff[0]] == t[diff[1]]):
        print("Yes")
    else:
        print("No")
