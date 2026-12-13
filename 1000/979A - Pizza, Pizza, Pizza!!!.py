"""
Problem: 979A - Pizza, Pizza, Pizza!!!
Rating: 1000
Link: https://codeforces.com/problemset/problem/979/A

Idea:
The pizza must be divided into n + 1 equal slices.

- If n = 0, only one slice is needed, so 0 cuts.
- If the number of slices is even, diametric cuts
  can create two equal slices each.
- If the number of slices is odd, one cut is needed
  for each slice.

"""

n = int(input())
slices = n + 1
if n == 0:
    print(0)
elif slices % 2 == 0:
    print(slices // 2)
else:
    print(slices)
