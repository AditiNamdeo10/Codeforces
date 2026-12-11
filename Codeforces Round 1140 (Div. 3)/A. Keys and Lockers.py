t=int(input())
for _ in range(t):
    n=int(input())
    lst=list(map(int,input().split()))
    ans=16
    for num in lst: 
        #num%3==1 : ,num%3==2:b, num%3==0:w
        if num%3 !=2: 
            ans=min(ans,num)
            
    if ans==16:
        print(-1)
    else:
        print(ans)
