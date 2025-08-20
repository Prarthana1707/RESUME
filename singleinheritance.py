class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("Name:",self.name)
        print("age:",self.age)
class student(person):
    def __init__(self,name,age,student_id,course):
        super().__init__(name,age)
        self.student_id=student_id
        self.course=course
    def display(self):
        super().display()
        print("Student Id:",self.student_id)
        print("Course:",self.course)
std1=student("Prar","8","567","telecom")
std1.display()
        
#super() is a built-in function in Python that lets you call a method from the parent (super) class.

#It’s commonly used to:

#Call the parent class’s constructor (__init__)

#Call overridden methods in the parent class

