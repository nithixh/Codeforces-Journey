"""
Problem: 265B - Roadside Trees (Simplified Edition)
Rating: 1000
Link: https://codeforces.com/problemset/problem/265/B

Idea:
Liss starts at height 0 on the first tree.

- Climb the first tree: h[0] seconds.
- For every next tree, walk up or down by the
  absolute difference between consecutive heights.
- Eat one nut on each tree: n seconds.
- Jump between consecutive trees: n - 1 seconds.

Total time = h[0] + sum of absolute differences + 2*n - 1.
"""

n = int(input())
h = [int(input()) for _ in range(n)]
ans = h[0] + 2 * n - 1
for i in range(1, n):
    ans += abs(h[i] - h[i - 1])
print(ans)
