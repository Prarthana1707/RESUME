class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None
def delete(h):
    if h==None:
        return None
    else:
        temp=h
        while temp.next is not None:
            temp1=temp
            temp=temp.next
            
    temp1.next=None
   
    
   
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

h=delete(h)
printlist(h)
