for _ in range(int(input())):
    a = int(input())
    if a%2==0:
        b = [-1,2]
        c = [-1,3]*((a-2)//2)+b
        print(*c)
    else:
        c = [-1,3]*(a//2)+[-1] 
        print(*c)   