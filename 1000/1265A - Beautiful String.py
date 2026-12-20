"""
Problem: 1265A - Beautiful String
Rating: 1000
Link: https://codeforces.com/problemset/problem/1265/A

Idea:
Replace every '?' with a character from 'a', 'b', 'c'
that is different from its adjacent characters.

Since there are 3 possible characters, we can always
find a valid choice if one exists.

After replacing all '?', check whether any two
consecutive characters are equal.

If they are equal, print -1. Otherwise, print the
resulting beautiful string.
"""

t = int(input())
for _ in range(t):
    s = list(input().strip())
    n = len(s)
    for i in range(n):
        if s[i] == '?':
            for ch in 'abc':
                if (i == 0 or s[i - 1] != ch) and \
                   (i == n - 1 or s[i + 1] != ch):
                    s[i] = ch
                    break
    valid = True
    for i in range(1, n):
        if s[i] == s[i - 1]:
            valid = False
            break
    if valid:
        print(''.join(s))
    else:
        print(-1)
