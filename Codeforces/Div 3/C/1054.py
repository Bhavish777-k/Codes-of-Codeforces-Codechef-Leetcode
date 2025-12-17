for _ in range(int(input())):
    a,b = map(int,input().split())
    c = list(map(int,input().split()))
    d = set(x for x in range(b))
    e = set()
    for i in range(a):
        if c[i]!=b:
            e.add(c[i])
    f = d-e
    g = c.count(b)
    print(max(len(f),g))
    