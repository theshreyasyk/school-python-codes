#check weather the number entered is zero or a non-zero number, if non zero check wether if its a positive or negetive number
n=int(input("Enter the number to be checked"))
if n==0:
    print('The number entered is zero')
else:
    if n>0:
        print("The number entered is a positive number")
    else:
        print("The number entered is a negative number")
