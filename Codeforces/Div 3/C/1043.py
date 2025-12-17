for _ in range(int(input())):
    a = int(input())
    x = 0
    while a>0:
        i =0
        while 3 ** (i+1)<=a:
            i+=1
        x += ((3**(i+1))+(i*(3**(i-1))))
        a -= 3**i
    print(int(x))