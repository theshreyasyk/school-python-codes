# write a program to check if the entered year is a leap year or not
n=int(input("Enter the year"))
p=n%4
if p==0:
    print("The entered year is a leap year")
else:
    print("The entered year is not a leap year")
