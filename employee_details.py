class Person:
    def __init__(self, name, idnumber):
       self.name = name
       self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)   

class Employee( Person ): 
    def __init__(self , name , idnumber , salary , post):
        #Invoking the parent class constructor
        Person.__init__(self , name , idnumber)
        self.salary = salary
        self.post = post   

    def display1(self):
        print(self.salary)  
        print(self.post)   

obj = Employee('Rahul', 886012, 200000, "Intern")
obj.display()
obj.display1()              
