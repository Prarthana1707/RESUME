class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None
def deleteatpos(h,p):
    
    
    if p==1:
        h=h.next
    else:
        t=h
        for i in range(p-2):
            
       
            
            t=t.next
            
        
    
    
    t.next=t.next.next
    
   
    return h    
def printlist(h):
    temp=h
    while(temp!=None):
        print(temp.key)
        temp=temp.next        
        
        
temp1=Node(10)
temp2=Node(20)
temp3=Node(30)
temp1.next=temp2
temp2.next=temp3
h=temp1
p=int(input("Enter the position"))
h=deleteatpos(h,p)


printlist(h)
