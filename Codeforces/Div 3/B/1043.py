for _ in range(int(input())):
    n = int(input())
    ans = []
    p =10
    for i in range(1,19):
        d = 1+p
        if n%d==0:
            ans.append(n//d)
        p *=10
    if not ans:
        print(0)
    else:
        ans.sort()
        print(len(ans))
        print(*ans)
        