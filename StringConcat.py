m=input("enter first string:")
s=input("enter second string:")
if(len(s)==8):
    print((s[0:3])+m+(s[4:8])) #first string inside the second
else:
    print("error")