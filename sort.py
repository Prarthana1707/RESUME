def sort(l):
    for x in l:
        for y in l[x+1:] :
            if y<x:
                return 0
    return 1
l=[1,2,3,4,5]
if (sort(l)):
    print("Sorted")
else:
    print("Not sorted")
            
    
