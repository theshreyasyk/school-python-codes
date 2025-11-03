'''# sum of even numbers till n
n=int(input("Enter the limit"))
s=0
for i in range(0,n+1,2):
    s=s+i
print("The sum of numbers till",n," is ",s)'''
# sum of odd numbers till n
n=int(input("Enter the limit"))
s=0
for i in range(1,n+1,2):
    s=s+i
print("The sum of numbers till",n," is ",s)
