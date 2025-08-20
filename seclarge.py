l=[1,2,3,4,5]
if len(l)<=1:
    print("None")
large=l[0]
secl=None
for x in l[1:]:
    if x>large:
        secl=large
        large=x
    elif x!=large:
        if secl==None or secl<x:
            secl=x
print(secl)        
#theta(n) but one traversal
