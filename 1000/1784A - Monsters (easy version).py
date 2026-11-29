"""
Problem: 1784A - Monsters (easy version)
Rating: 1000
Link: https://codeforces.com/problemset/problem/1784/A

Idea:
We can use type 1 spells to reduce monster health and then
use the type 2 spell to damage all monsters repeatedly.

For the type 2 spell to repeat, at least one monster must
have health 1 before using it.

Suppose we make the spell cover health levels 1 to m.
We need to assign a different monster to each level.

Sort the health values and greedily select the smallest
available monster that can cover each level.

For each possible m:
1. The type 2 spell deals m+1 total damage.
2. Calculate the type 1 damage needed for unselected monsters.
3. Calculate the extra damage needed for selected monsters
   to cover levels 1, 2, ..., m.

Take the minimum cost over all possible m.
"""

from bisect import bisect_right
t = int(input())
for _ in range(t):
    n = int(input())
    a = sorted(map(int, input().split()))
    pref = [0]
    for x in a:
        pref.append(pref[-1] + x)
    b = []
    p = 0
    for level in range(1, n + 1):
        while p < n and a[p] < level:
            p += 1
        if p == n:
            break
        b.append(a[p])
        p += 1
    pb = [0]
    for x in b:
        pb.append(pb[-1] + x)
    ans = float('inf')
    for m in range(1, len(b) + 1):
        damage = m + 1
        idx = bisect_right(a, damage)
        cost = (pref[n] - pref[idx]) - (n - idx) * damage
        j = bisect_right(b, damage, 0, m)
        selected = pb[j] + (m - j) * damage
        cost += selected - (m * (m + 1)) // 2
        ans = min(ans, cost)
    print(ans)
