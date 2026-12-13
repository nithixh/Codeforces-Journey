"""
Problem: 979A - Pizza, Pizza, Pizza!!!
Rating: 1000
Link: https://codeforces.com/problemset/problem/979/A

Idea:
The pizza must be divided into n + 1 equal slices.

- If the number of slices is even, each straight cut
  through the center creates 2 equal slices.
  So, cuts needed = (n + 1) // 2.

- If the number of slices is odd, we need one cut
  for each slice.
  So, cuts needed = n + 1.

"""

n = int(input())
slices = n + 1
if slices % 2 == 0:
    print(slices // 2)
else:
    print(slices)
