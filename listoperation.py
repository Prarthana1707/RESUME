car=["bmw","honda","jaguar"]
c=int(input("1:accesing,2:insertion 3:deletion "))
if c==1:
    indx=int(input("Index:"))
    print(car[indx])
elif c==2:
    ch=int(input("1:to append athe end,2:to append at a position "))
    ele=input("enter the element:")
    if ch==1:
        car.append(ele)
        print(car)
    elif ch==2:
        pos=int(input("Enter the position"))
        car.insert(pos,ele)
        print(car)
    else:
        print("invalid")
elif c==3:
    ch=int(input("1:to delete using remove ,2:to remove using del "))
    if ch==1:
        ele=input("enter the element:")
        car.remove(ele)
        print(car)
    elif ch==2:
        indx=int(input("Index:"))
        del car[indx]
        print(car)
    else:
        print("invalid")    
        
else:
        print("invalid choice")    
