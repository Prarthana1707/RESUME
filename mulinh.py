class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class employee:
    def __init__(self,ide):
        self.ide=ide
    def display(self):
        print("Id:",self.ide)
class manager(person,employee):
    def __init__(self,name,age,ide,department):
        person.__init__(self,name,age)
        employee.__init__(self,ide)
        self.department=department
    def display(self):
        print("name",self.name)
        print("age",self.age)
        employee.display(self)
        print("department:",self.department)
human=manager("prar","25","65","Tech")
human.display()
    
    
