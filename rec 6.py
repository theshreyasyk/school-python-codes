#program to reverse the digit of a number
n=int(input("Enter the number who digits are to be reversed"))
r=0
while n!=0:
    i=n%10
    r=r*10+i
    n=n//10
print("The number after reversing the digits is",r)
