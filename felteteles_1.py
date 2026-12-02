print("Az elso szam")
a = int(input())
print("A masodik szam")
b = int(input())
print("A harmadik szam")
c = int(input())
S = 0
if a%5 != 0:
    S = S + a
if b%5 != 0:
    S = S + b
if c%5 > 0:
    S = S + c
print("Az osszeg", S)