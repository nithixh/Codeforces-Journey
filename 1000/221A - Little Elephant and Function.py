"""
Problem: 221A - Little Elephant and Function
Rating: 1000
Link: https://codeforces.com/problemset/problem/221/A

Idea:
The recursive function first calls f(x-1), then swaps
the elements at positions x-1 and x.

Therefore, the swaps happen in this order:
(1, 2), (2, 3), (3, 4), ..., (n-1, n).

To make the final array sorted, place n at the beginning
and all remaining numbers in ascending order.

Required permutation:
n, 1, 2, 3, ..., n-1

Each swap moves n one position to the right,
eventually producing the sorted array.
"""

n = int(input())
ans = [n] + list(range(1, n))
print(*ans)
