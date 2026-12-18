"""
Problem: 1223B - Strings Equalization
Rating: 1000
Link: https://codeforces.com/problemset/problem/1223/B

Idea:
If the two strings have at least one common character,
the answer is always YES.

We can use adjacent operations to transform both strings
into strings consisting entirely of that common character.

Otherwise, it is impossible to make the strings equal.

So, check whether the sets of characters in both strings
have a non-empty intersection.
"""

q = int(input())
for _ in range(q):
    s = input().strip()
    t = input().strip()
    if set(s) & set(t):
        print("YES")
    else:
        print("NO")
