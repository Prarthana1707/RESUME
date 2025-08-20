class Node:
    def __init__(self,key):
        self.key=key
        
        self.next=None
def searchlist(head,e):
    temp=head
    c=0
    while(temp!=None):
        c=c+1
        if temp.key==e:
            return c
        temp=temp.next
    return -1    
        
temp1=Node(10)
temp2=Node(20)
temp3=Node(30)
temp1.next=temp2
temp2.next=temp3
head=temp1
e=int(input("Enter the key to be searched"))
print(searchlist(head,e))
