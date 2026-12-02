a=int(input())
b=int(input())
c=int(input())
d=int(input())
S=0
if a%2==0 and a%3==0:
    S=S+a
if b%2==0 and b%3==0:
    S=S+b 
if c%2==0 and c%3==0:
    S=S+c 
if d%2==0 and d%3==0:
    S=S+d 
print(S)    

