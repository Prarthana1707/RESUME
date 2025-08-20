class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None
def insertatbegin(h,k):
    temp=Node(k)
    temp.next=h
    h=temp
   
    return h    
def printlist(h):
    temp=h
    while(temp!=None):
        print(temp.key)
        temp=temp.next        
        
        
h=None    
h=insertatbegin(h,80)
h=insertatbegin(h,60)
h=insertatbegin(h,90)

printlist(h)


