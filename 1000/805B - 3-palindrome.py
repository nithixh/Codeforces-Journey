"""
Problem: 805B - 3-palindrome
Rating: 1000
Link: https://codeforces.com/problemset/problem/805/B

Idea:
A palindrome of length 3 occurs when the first and third
characters are equal (s[i] == s[i+2]).

We can avoid this using only 'a' and 'b' by repeating
the pattern "aabb".

This pattern never has equal characters at a distance of 2,
so no palindrome of length 3 can occur.

Since we use no 'c' characters, the number of 'c's is
already minimum (zero).
"""

n = int(input())
s = "aabb" * (n // 4) + "aabb"[:n % 4]
print(s)
