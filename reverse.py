l=[1,2,3,4,5]
def reverse(l):
    s=0
    e=len(l)-1
    while s<e:
        l[s],l[e]=l[e],l[s]
        s=s+1
        e=e-1
    return l    
print(reverse(l))
l.reverse()
print(l)
l2=list(reversed(l))
print(l2)
print(l[: :-1])
        
