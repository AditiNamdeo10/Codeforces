t=int(input())
for _ in range(t):
    n, m=map(int,input().split())
    p=input()
    q=input()
    flag=True
    for i in q:
        if i not in p:
            flag=False
            break
        else:
            p=p.replace(i,"",1)
    
    if flag and sorted(p) == sorted("six"):
        print("YES")
    else:
        print("NO")