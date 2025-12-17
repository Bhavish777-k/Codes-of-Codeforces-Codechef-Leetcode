for _ in range(int(input())):
    a = int(input())
    b = list(map(int,input().split()))
    b.sort()
    ans = -10**8
    for i in range(0,a-1,2):
        ans = max(ans,b[i+1]-b[i])
    print(ans)    