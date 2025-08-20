from collections import deque
class Stack:
    def __init__(self):
        self.q1=deque()
        self.q2=deque()
    def push(self,x):
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.popleft())
        self.q1,self.q2=self.q2,self.q1
    def pop(self):
        if self.q1:
            self.q1.pop()
    def top(self):
        if self.q1:
            return self.q1[0]
        else:
            return None
    def size(self):
        return len(self.q1)
    
        
        

obj1=Stack()
obj1.push(30)
obj1.push(20)
obj1.push(10)
obj1.push(40)


obj1.pop()
print(obj1.top())
print(obj1.size())
