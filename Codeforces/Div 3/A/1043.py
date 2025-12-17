for _ in range(int(input())):
    a = int(input())
    b = list(input())
    c = int(input())
    d = input().strip()
    e = input().strip()
    r = []
    l = []
    for i in range(c):
        if e[i]=='D':
            l.append(d[i])
        else:
            r.append(d[i])
    ans = r[::-1]+b+l 
    print(''.join(ans))           