"""
Problem: 1117B - Emotes
Rating: 1000
Link: https://codeforces.com/problemset/problem/1117/B

Idea:
To maximize happiness, always use the two emotes with the
highest values.

Use the maximum-valued emote k times, then use the
second-highest emote once. Repeat this pattern.

There are m // (k + 1) complete patterns and
m % (k + 1) remaining uses.

Calculate the total happiness using these counts.
"""

n, m, k = map(int, input().split())
a = sorted(map(int, input().split()), reverse=True)
first = a[0]
second = a[1]
groups = m // (k + 1)
remaining = m % (k + 1)
ans = groups * (k * first + second) + remaining * first
print(ans)
