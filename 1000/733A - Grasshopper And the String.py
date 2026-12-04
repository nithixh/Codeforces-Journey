"""
Problem: 733A - Grasshopper And the String
Rating: 1000
Link: https://codeforces.com/problemset/problem/733/A

Idea:
The grasshopper can only land on vowels: A, E, I, O, U, Y.

We need to find the maximum distance between consecutive
vowels, including:
1. The starting position before the first character (0).
2. The ending position after the last character (n+1).

Track the position of the previous vowel.
For every vowel, calculate the distance from the previous
position and update the maximum jump distance.

Finally, check the distance from the last vowel to n+1.
The maximum distance is the minimum required jump ability.
"""

s = input()
vowels = "AEIOUY"
prev = 0
ans = 0
for i in range(len(s)):
    if s[i] in vowels:
        ans = max(ans, i + 1 - prev)
        prev = i + 1
ans = max(ans, len(s) + 1 - prev)
print(ans)
