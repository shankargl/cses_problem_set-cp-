''''
Chef wants to visit the same museum on each of the next 
N
N days.

The museum sells tickets every day. A ticket bought on day 
i
i costs 
A
i
A 
i
​
 , and it can be used on day 
i
i or on any later day. Each ticket can be used for only one visit, and Chef can buy any number of tickets on any day.

Find the minimum total amount Chef has to pay to visit the museum on all 
N
N days.
'''

# cook your dish here
import sys
input=sys.stdin.readline
t=int(input())
for _ in range(t):
    N=int(input())
    arr=list(map(int,input().split()))

    pre=arr[0]
    ans=arr[0]
    for i in range(1,N):
        if arr[i]>pre:
            ans+=pre
        else:
            ans+=arr[i]
            pre=arr[i]

    print(ans)