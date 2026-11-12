t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    
    s=a+b+c
    if s%3:
        print("NO")
        continue
    x=s//3
    arr=sorted([a,b,c])
    
    if arr==[x-1,x,x+1]:
        print("YES")
    else:
        print("NO")