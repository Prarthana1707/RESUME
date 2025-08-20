class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
head=Node(25)
head.next=Node(15)
head.next.next=Node(35)
head.next.next.next=Node(45)
head.next.next.next.next=head
