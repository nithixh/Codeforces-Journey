"""
Problem: 864A - Fair Game
Rating: 1000
Link: https://codeforces.com/problemset/problem/864/A

Idea:
For the game to be fair, exactly two distinct numbers must
exist in the array, and each number must appear exactly n//2 times.

Use a dictionary to count the frequency of each number.

If there are exactly two distinct numbers with equal frequencies,
print YES and those two numbers. Otherwise, print NO.
"""

n = int(input())
a = [int(input()) for _ in range(n)]
freq = {}
for x in a:
    freq[x] = freq.get(x, 0) + 1
if len(freq) == 2:
    x, y = freq.keys()
    if freq[x] == freq[y]:
        print("YES")
        print(x, y)
    else:
        print("NO")
else:
    print("NO")
