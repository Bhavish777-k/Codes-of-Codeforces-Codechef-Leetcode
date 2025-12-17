for _ in range(int(input())):
    a = int(input())
    b = list(map(int,input().split()))
    c = []
    if a%2==0:
        for i in range(a):
            c.append(a-b[i]+1)
        print(*c)    
    else:
        for i in range(a):
            if b[i]!=a:
                c.append(a-b[i])
            else:
                c.append(a)
        print(*c)        
                            