x=int(input())

for _ in range(x):
  z=list(input().strip())
  y=[]
  e=True
  while z:
    k=z.pop()
    
    if k==')':
      y.append(k)
    else:
      if y:
        y.pop()
      else:
        
        e=False
        break
  if e and not y:
    print("YES")
  else:
    print("NO")


    
