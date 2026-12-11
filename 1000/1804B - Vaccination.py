"""
Problem: 1804B - Vaccination
Rating: 1000
Link: https://codeforces.com/problemset/problem/1804/B

Idea:
Process patients in increasing order of arrival time.

For the first unvaccinated patient at time t[i]:
- Open a pack at time t[i] + w (the latest time
  this patient can wait).
- The pack remains usable until t[i] + w + d.
- Vaccinate at most k patients whose arrival times
  are within this period.

Repeat until all patients are vaccinated.

Opening the pack as late as possible allows us to
vaccinate the maximum number of consecutive patients.
"""

t = int(input())
for _ in range(t):
    n, k, d, w = map(int, input().split())
    a = list(map(int, input().split()))
    packs = 0
    i = 0
    while i < n:
        packs += 1
        limit = a[i] + w + d
        count = 0
        while i < n and a[i] <= limit and count < k:
            i += 1
            count += 1
    print(packs)
