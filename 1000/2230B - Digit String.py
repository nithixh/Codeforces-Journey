"""
Problem: 2230B - Digit String
Rating: 1000
Link: https://codeforces.com/problemset/problem/2230/B

Idea:
A beautiful string cannot contain:
1. The digit '4', because 4 itself is divisible by 4.
2. A '1' or '3' before a '2', because we can select
   those two digits to form 12 or 32, both divisible by 4.

Therefore, a valid string must have all its '2's before
all its '1's and '3's. We can remove the '4's.

Try every possible split:
- Keep all '2's before the split.
- Keep all '1's and '3's after the split.

Find the maximum number of characters we can retain.
The answer is n minus that maximum.
"""

t = int(input())
for _ in range(t):
    s = input()
    n = len(s)
    suffix = sum(1 for x in s if x == '1' or x == '3')
    prefix = 0
    ans = suffix
    for x in s:
        if x == '2':
            prefix += 1
        elif x == '1' or x == '3':
            suffix -= 1
        ans = max(ans, prefix + suffix)
    print(n - ans)
