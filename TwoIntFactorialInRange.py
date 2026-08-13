def twointfactrange( L,B):
    factorial=1
    for i in range(L,B+1):
        factorial=factorial+i
        return factorial
    L=int(input("enter L"))
    B=int(input("enter B"))

print(twointfactrange(1,3))