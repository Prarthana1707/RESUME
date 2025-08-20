class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def delete(head):
    
    temp=head
    if head==None:
        return None
    elif head.next==head:
        return None
    while(temp.next!=head):
       
        temp=temp.next
    temp.next=head.next
    head=head.next
    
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
head=delete(head)
printlist(head)
