for _ in range(int(input())):
    a = int(input())
    b = list(map(int,input().split()))
    if b[0]==-1 and b[-1]==-1:
        b[0]=b[-1]=0
    elif b[0]==-1 and b[-1]!=-1:
        b[0]=b[-1]
    elif b[0]!=-1 and b[-1]==-1:
        b[-1]=b[0]
    for i in range(1,a-1):
        if b[i]==-1:
            b[i]=0
    print(abs(b[-1]-b[0]))    
    print(*b)                