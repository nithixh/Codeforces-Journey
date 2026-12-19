"""
Problem: 1195A - Drinks Choosing
Rating: 1000
Link: https://codeforces.com/problemset/problem/1195/A

Idea:
Each set contains 2 portions of the same drink.

Count how many students prefer each drink.
Let odd be the number of drink types preferred by
an odd number of students.

We have (n + 1) // 2 sets available.

Every odd frequency requires one extra set when
compared to pairing students of the same drink.

The number of sets we cannot accommodate is:
    max(0, (odd - n % 2) // 2)

Each such set means one student cannot get their
favorite drink.

Therefore, the answer is n minus this number.
"""

n, k = map(int, input().split())
freq = [0] * (k + 1)
for _ in range(n):
    x = int(input())
    freq[x] += 1
odd = sum(count % 2 for count in freq)
ans = n - max(0, (odd - n % 2) // 2)
print(ans)
