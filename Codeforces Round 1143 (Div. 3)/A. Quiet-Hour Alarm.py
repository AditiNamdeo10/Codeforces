t=int(input())

for _ in range(t):
    a,d,l,r,k=map(int,input().split())
    time=a

    for i in range(k):
        if l<=time<=r:
            time=r+1
        
        if i<k-1:
            time+=d 

    print(time)