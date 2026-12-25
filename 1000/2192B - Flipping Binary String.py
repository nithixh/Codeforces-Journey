"""
Problem: 2192B - Flipping Binary String
Rating: 1000
Link: https://codeforces.com/problemset/problem/2192/B

Idea:
Let k be the number of operations.

Each position is flipped k times, except when its own
index is selected, in which case it is flipped k-1 times.

To make all bits zero:

1. If the number of zeros is odd, select all zero positions.
   The number of operations will be odd, so every zero stays
   zero and every one becomes zero.

2. Otherwise, if the number of ones is even, select all
   one positions. The number of operations will be even,
   making every bit zero.

3. If neither condition holds, the answer is -1.
"""

t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    zeros = [i + 1 for i in range(n) if s[i] == '0']
    ones = [i + 1 for i in range(n) if s[i] == '1']
    if len(zeros) % 2 == 1:
        ans = zeros
    elif len(ones) % 2 == 0:
        ans = ones
    else:
        print(-1)
        continue
    print(len(ans))
    print(*ans)
