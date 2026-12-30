# cook your dish here
t=int(input())
for _ in range(t):
    N=int(input())
    arr=list(map(int,input().split()))
    
    pre=[0]*(N+1)
    for x in arr:
        pre[x]+=1
    print(pre)
    count=0
    for i in range(N):
        ele=arr[i]
        pre[ele]-=1
        maxi=max(pre)
        if pre[ele]==maxi:
            count+=1
        pre[ele]+=1
    print(count)
                
        