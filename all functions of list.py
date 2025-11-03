'''sort in descending order
   reverse the list
   find the frequency of an element'''

'''
Functions in python
Add an element to the list          -> l.append(x)
Insert an element to the list       -> l.insert(index.k)
extend the list                     -> l.extend(L1)
remove an element                   -> l.remove("the element u want to remove, not the index of it")
pop an element                      -> a=l.pop(index)
                                       print("The value popped is",a)
clear the list                      -> l.clear()
return the index of value in list   -> l.index(value, ex 500)
find the freq of the element        -> p=l.count(value, ex 500)
                                       print(p,"is the freq of 500 in the list")
sort the items(asending/descending) -> l.sort() (given asending order)
                                       l.sort(Reverse=True)
reverse the order of elements       -> l.reverse()
copy (returns the copy of list)     -> L1=l.copy()
                                       print(L1)
'''

l=eval(input("Enter the list"))
while True:
    print(" 1- Sort in desending order")
    print(" 2- reverse the list")
    print(" 3- Find the frequency of an element in the list")
    print(" 4- add an element")
    print(" 5- remove an element")
    print(" 6- pop an element")
    print(" 7- extend the list")
    print(" 8- insert an element")
    print(" 9- give index of certain element")
    print(" 10-Exit")
    choice=int(input("Enter your choice"))
    if choice==4:
        e=int(input('Enter the element to be added')) 
        l.append(e)
        print("The new list is",l)
    elif choice==1:
        l.sort(reverse=True)
        print("The new list is",l)
    elif choice ==2:
        l.reverse()
        print(l)
    elif choice==3:
        y=int(input("Enter the element of which you want to find freq"))  
        l3=l.count(y)
        print('The freq of',y,"is",l3)
    elif choice==5:
        x=int(input("Enter the element you want to remove"))
        l.remove(x)
        print(l)
    elif choice==6:
        z=int(input("Enter the index of the element to be popped"))
        l.pop(z)
        l6=l.pop(z)
        print(l,l6)
    elif choice==7:
        l7=eval(input("Enter the list to be extended to the original list"))
        l.extend(l7)
        print(l)
    elif choice==8:
        q=str(input("Enter the element to be inserted"))
        w=int(input("Enter the index of the element"))
        l.insert(w,q)
        print(l)
    elif choice==9:
        e=int(input("Enter the element of which u want to index of"))
        l10=l.index(e)
        print(l10)
    else:
        break











    
