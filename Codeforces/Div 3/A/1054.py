for _ in range(int(input())):
    a = int(input())
    b = list(map(int,input().split()))
    c = b.count(-1)
    print(b.count(0)) if c%2==0 else print(b.count(0)+2)
