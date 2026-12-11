n=int(input())
lst=list(map(int,input().split()))
ans=[0] * n
idx=0
for i in range(n):
    ans[lst[i]-1]=i+1
    idx+=1
print(*ans)


