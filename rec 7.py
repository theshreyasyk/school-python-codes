
n=int(input("Enter the number of terms"))
f1=0
f2=1
print(f1,f2)
for i in range(n-2):
    f3=f1+f2
    print(f3)
    f1=f2
    f2=f3


    
