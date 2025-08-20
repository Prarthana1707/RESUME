lis=[1,2,3,4]
x=int(input("Enter element"))
def lasocc(lis,x):
    for i in range(0,len(lis)):
        if lis[i]==x:
            if lis[i+1]!=lis[i]:
                return i
        
    return -1
print(lasocc(lis,x))        
