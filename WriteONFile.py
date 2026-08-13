

f=open(r"C:\Users\mulad\Desktop\my files\saved files\Download\LAB5_DEV1A_218078381\multiples.txt","w")
for i in range(1,91):
    if(i%6==0):
      print(i)
      f.write(str(i)+"\n")

f.close()