"""
Problem: 1598B - Groups
Rating: 1000
Link: https://codeforces.com/problemset/problem/1598/B

Idea:
Try every pair of different days.

For a pair of days, count:
1. Students who can attend the first day.
2. Students who can attend the second day.
3. Students who cannot attend either day.

A valid division is possible if:
- At least n//2 students can attend the first day.
- At least n//2 students can attend the second day.
- No student is unable to attend both days.

The students who can attend both days can be assigned
to either group to make their sizes equal.

If any pair satisfies these conditions, print YES.
Otherwise, print NO.
"""

t = int(input())
for _ in range(t):
    n = int(input())
    a = [list(map(int, input().split())) for _ in range(n)]
    possible = False
    for i in range(5):
        for j in range(i + 1, 5):
            cnt1 = 0
            cnt2 = 0
            cntno = 0
            for k in range(n):
                if a[k][i] == 1:
                    cnt1 += 1
                if a[k][j] == 1:
                    cnt2 += 1
                if a[k][i] == 0 and a[k][j] == 0:
                    cntno += 1
            if cnt1 >= n // 2 and cnt2 >= n // 2 and cntno == 0:
                possible = True
                break
        if possible:
            break

    print("YES" if possible else "NO")
