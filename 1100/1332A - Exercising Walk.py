"""
Problem: 1332A - Exercising Walk
Rating: 1100
Link: https://codeforces.com/problemset/problem/1332/A

Idea:
The final x-coordinate will be x - a + b, and the final
y-coordinate will be y - c + d.

Both final coordinates must lie inside the given rectangle.

Additionally, if the rectangle has zero width (x1 == x2),
no left or right movement is possible.

Similarly, if the rectangle has zero height (y1 == y2),
no up or down movement is possible.

Check these conditions for every test case.
"""

t = int(input())
for _ in range(t):
    a, b, c, d = map(int, input().split())
    x, y, x1, y1, x2, y2 = map(int, input().split())
    final_x = x - a + b
    final_y = y - c + d
    if (x1 <= final_x <= x2 and
        y1 <= final_y <= y2 and
        (x1 != x2 or a + b == 0) and
        (y1 != y2 or c + d == 0)):
        print("YES")
    else:
        print("NO")
