class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def delete(head,pos):
    c=0
    temp=head.next
    if head==None :
        return None
    while(temp.next!=head):
            temp1=temp
            temp=temp.next
            c=c+1
    c=c+1        
    
    if pos==1:
        
        temp.next=head.next
        head=head.next
    
    elif pos!=c:
        t=head    
        for i in range(pos-2):
            t=t.next
        t.next=t.next.next
    elif pos==c:
        temp1.next=head
        
        
       
       
    
    
    return head
        
    
def printlist(head):
    print(head.data)
    temp=head.next
    while(temp!=head):
        print(temp.data)
        temp=temp.next
head=Node(25)
head.next=Node(15)
head.next.next=Node(35)
head.next.next.next=Node(45)
head.next.next.next.next=head
head=delete(head,2)
printlist(head)
