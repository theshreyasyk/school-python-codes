#write a program to generate the electricity bill
n=int(input("Enter the number of units consumed"))
if n<=100:
    p=100+n*1
elif n<=200:
    p=100+100*1+(n-100)*1.5
else:
    p=100+100*1+100*1.5+(n-200)*2
print("The electricity bill is",p)    
