for _ in range(int(input())):
    a = int(input())
    b = list(map(int,input().split()))
    if b[0]!=b[-1]:
        c = ['R','B']
        d = ['R']*(a-2)
        e = c+d
        f = ''.join(e)
        print('YES')
        print(f)
    else:
        print('NO')    