for _ in range(int(input())):
    a = int(input())
    b = input().strip()
    if b==b[::-1]:
        print(0)
        print()
    else:
        c = []
        for i in range(a):
            if b[i]=='0':
                c.append(i+1)
        print(len(c)) 
        print(*c)           