#check if the number entered is a prime or not
n=int(input("Enter the number you want to check"))
i=1
count=0
while i<=10:
    if n%i==0:
        count=count+1
    i=i+1
if count<2:
    print("The number entered is a prime number")
else:
    print("The number entered is not a prime number")
