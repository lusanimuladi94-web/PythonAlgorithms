#question1
def lm(a,x,y):
    f=((a**2/x)+(y*y*y))**0.5
    return f
a=int(input("enter a:"))
x=int(input("enter x:"))
y=int(input("enter y:"))
print(lm(a,x,y))