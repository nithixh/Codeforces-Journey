"""
Problem: 143A - Help Vasilisa the Wise 2
Rating: 1000
Link: https://codeforces.com/problemset/problem/143/A

Idea:
We need to fill a 2x2 grid with four distinct numbers
from 1 to 9.

Let the grid be:
    a b
    c d

The given sums are:
    a + b = r1
    c + d = r2
    a + c = c1
    b + d = c2
    a + d = d1
    b + c = d2

Try every possible value of a from 1 to 9.

Using the equations, calculate:
    b = r1 - a
    c = c1 - a
    d = d1 - a

Check whether:
1. All four numbers are between 1 and 9.
2. All four numbers are distinct.
3. The remaining three sum conditions are satisfied.

If a valid arrangement is found, print it.
Otherwise, print -1.
"""

r1, r2 = map(int, input().split())
c1, c2 = map(int, input().split())
d1, d2 = map(int, input().split())
found = False
for a in range(1, 10):
    b = r1 - a
    c = c1 - a
    d = d1 - a
    values = [a, b, c, d]
    if all(1 <= x <= 9 for x in values):
        if len(set(values)) == 4:
            if c + d == r2 and b + d == c2 and b + c == d2:
                print(a, b)
                print(c, d)
                found = True
                break
if not found:
    print(-1)
