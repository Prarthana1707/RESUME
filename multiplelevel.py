class student:
    def __init__(self):
        self.name=""
        self.roll_no=""
    def acceptdetails(self) :
        self.name=input("Enter name ")
        self.roll_no=input("Enter roll number ")
class marks(student):
    def __init__(self):
        super().__init__()
        self.p=0.0
        self.sub_marks=[]
    def acceptmarks(self):
        print("enter the marks in 5 sub:")
        for i in range(1,6):
              
              mark=float(input(f"Enter marks in sub{i}:"))#not using in any other function in this class so no need self
              self.sub_marks.append(mark)
    def percentange(self):
        s=sum(self.sub_marks)
        self.p=s/5
class result(marks):
    def __init__(self):
        super().__init__()
    def display(self):
        print("Name:",self.name)
        print("ROLL no:",self.roll_no)
        print("Marks in 5 subjects:",self.sub_marks)
        print("Percentage:",self.p)#can call any  attributes defined in init used in any method
stud=result()
stud.acceptdetails()
stud.acceptmarks()
stud.percentange()
stud.display()
    
        
                  
       
