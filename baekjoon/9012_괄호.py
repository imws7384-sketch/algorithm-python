x=int(input())


for _ in range(x):
    z=list(input().strip())
    y=[]
    ok=True
    while z:
        k=z.pop()
        
        if k==')':
            y.append(k)
            
        else:
            if y:
                y.pop()
            else:
                ok=False
                
    if ok and not y:
        print("YES")
    else:
        print("NO")
