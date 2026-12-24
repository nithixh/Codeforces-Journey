"""
Problem: 1277A - Happy Birthday, Polycarp!
Rating: 1000
Link: https://codeforces.com/problemset/problem/1277/A

Idea:
A beautiful number consists of the same digit repeated.

There are only 9 possible beautiful numbers for each
number of digits.

Generate all such numbers using digits 1 to 9 and count
how many of them are less than or equal to n.
"""

t = int(input())
for _ in range(t):
    n = int(input())
    ans = 0
    for digit in range(1, 10):
        num = 0
        while num <= n:
            num = num * 10 + digit
            if num <= n:
                ans += 1
    print(ans)
