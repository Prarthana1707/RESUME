class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None
def insertatend(h,k):
    t=Node(k)
    temp=h
    if temp==None:
        return t
    else:
        while temp.next is not None:
            
            temp=temp.next
            
        
    
    temp.next=t    
    
   
    return h    
def printlist(h):
    temp=h
    while(temp!=None):
        print(temp.key)
        temp=temp.next        
        
        
h=None    
h=insertatend(h,80)
h=insertatend(h,60)
h=insertatend(h,90)

printlist(h)
