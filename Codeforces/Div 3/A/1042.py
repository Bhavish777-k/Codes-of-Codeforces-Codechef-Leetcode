for _ in range(int(input())):
    x = int(input())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    ans = 1
    for i in range(x):
        if a[i]>b[i]:
            ans += a[i]-b[i]
    print(ans)        