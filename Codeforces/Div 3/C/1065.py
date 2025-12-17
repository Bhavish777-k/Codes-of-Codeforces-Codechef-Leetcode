for _ in range(int(input())):
    x = int(input())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    ajisai_change = 0
    mai_change = 0
    fix = 0
    for i in range(x):
        if a[i]==b[i] and a[i]==b[i]==1:
            fix +=1
        elif a[i]!=b[i]:
            if i%2==0:
                ajisai_change +=1
            else:
                mai_change +=1
    if ajisai_change==mai_change:
        print('Tie')
    else:
        if ajisai_change>mai_change:
            print('Ajisai')
        elif ajisai_change<mai_change:
            print('Mai')                    
                       