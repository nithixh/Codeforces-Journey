"""
Problem: 547B - Mike and Feet
Rating: 1900
Link: https://codeforces.com/problemset/problem/547/B

Idea:
For every element, find the nearest strictly smaller element
on its left and right using monotonic stacks.

An element can be the minimum of every subarray contained
between these two smaller elements.

The maximum subarray length in which bears[i] can be the
minimum is:
width = nsi[i] - psi[i] - 2

Update res[width] with the maximum value of bears[i].

Finally, traverse res from right to left and propagate
the maximum value to smaller lengths, since if a value
is valid for a particular length, it is also valid for
every smaller length.

The two monotonic stack passes and the final traversal
take O(n) time.
"""

n=int(input())
bears=list(map(int,input().split()))
res=[0]*n
psi=[0]*n
nsi=[0]*n
st=[]
for i in range(n):
    while st and bears[st[-1]]>=bears[i]:
        st.pop()
    if not st:
        psi[i]=-1
    else:
        psi[i]=st[-1]
    st.append(i)
st=[]
for i in range(n-1,-1,-1):
    while st and bears[st[-1]]>=bears[i]:
        st.pop()
    if not st:
        nsi[i]=n
    else:
        nsi[i]=st[-1]
    st.append(i)
for i in range(n):
    width=nsi[i]-psi[i]-2
    res[width]=max(bears[i],res[width])
currmin=res[n-1]
for i in range(n-2,-1,-1):
    if res[i]<currmin:
        res[i]=currmin
    else:
        currmin=res[i]
print(*res)
