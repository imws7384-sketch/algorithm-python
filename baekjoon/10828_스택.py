import sys
input = sys.stdin.readline

num=int(input())
a=[]
for _ in range(num):
    cmd=input().split()
    
    if cmd[0]=='push':
        a.append(cmd[1])
    elif cmd[0]=='pop': 
        if a>0:
            print(a.pop())
            
        else: 
            print(-1)
  
    elif cmd[0]=='size':
        print(len(a))
    
    elif cmd[0]=='empty':
        if a:
            print(1)
        else:
            print(0)
        
    elif cmd[0]=='top':
        if a:
            print(a[-1])
        else:
            print(-1)
    
