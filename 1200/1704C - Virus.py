"""
Problem: 1704C - Virus
Rating: 1200
Link: https://codeforces.com/problemset/problem/1704/C

Idea:
Sort the initially infected houses and calculate the number of
uninfected houses in each gap between consecutive infected houses,
including the circular gap.

Process the gaps in descending order so that we protect the
largest gaps first.

For each gap, subtract 2 * days because the virus spreads
from both ends every day.

If the remaining gap is:
- 0 or less: No houses can be saved.
- 1: Save 1 house and spend 1 day.
- Greater than 1: Save (gap - 1) houses and spend 2 days.

Finally, subtract the number of saved houses from n.
"""

t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = sorted(map(int, input().split()))
    gaps = []
    for i in range(m - 1):
        gaps.append(a[i + 1] - a[i] - 1)
    gaps.append(n - a[-1] + a[0] - 1)
    gaps.sort(reverse=True)
    saved = 0
    days = 0
    for gap in gaps:
        gap -= 2 * days
        if gap <= 0:
            continue
        if gap == 1:
            saved += 1
            days += 1
        else:
            saved += gap - 1
            days += 2
    print(n - saved)
