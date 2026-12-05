"""
Problem: 462A - Appleman and Easy Task
Rating: 1000
Link: https://codeforces.com/problemset/problem/462/A

Idea:
For every cell, count the number of adjacent cells containing 'o'.

A cell can have at most 4 adjacent cells:
    Up, Down, Left and Right.

If any cell has an odd number of adjacent 'o' cells,
the answer is NO.

If every cell has an even number of adjacent 'o' cells,
the answer is YES.
"""

n = int(input())
a = [input() for _ in range(n)]
directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
possible = True
for i in range(n):
    for j in range(n):
        count = 0
        for dx, dy in directions:
            x = i + dx
            y = j + dy
            if 0 <= x < n and 0 <= y < n:
                if a[x][y] == 'o':
                    count += 1
        if count % 2 != 0:
            possible = False
            break
    if not possible:
        break
print("YES" if possible else "NO")
