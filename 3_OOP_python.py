############
#   Q1
############
print('Q1')
class Student_class1:
    def __init__(self, name=None, id=None):
        self.name = name
        self.id = id

    def student_info(self):
        print(f"Name: {self.name.title()} \tID: {self.id}.")
        
    def display(self):
        pass

student1 = Student_class1('jerin', 33)
student1.student_info()

student2 = Student_class1('jui', 13)
student2.student_info()

# ############
# #   Q2
# ############
print('Q2')
#SINGLE INHERITANCE
print('Single Inheritance:') 
class Student_class2:
    def __init__(self, sub_name, grade):
        self.sub_name = sub_name
        self.grade = grade
  
    def subject(self):
        return f'I got {self.grade} in {self.sub_name.title()}.'

class Teacher(Student_class2):
    def subject(self):
        #Applied override method  
        return f'{self.grade} is highest grade in {self.sub_name.title()}.'


mina = Teacher('math', 3.50)
print(mina.subject())
print()

#MULTILEVEL INHERITANCE
print('Multilevel Inheritance:') 
class Subject:
    def __init__(self, name):
        self.name = name

    def course(self):
        print("All courses are important.")

class Semester(Subject):
    def course(self):
        print(f"{self.name.title()} is a  major course.")
   
class Faculty(Semester):
    def course(self):
        print(f'Course is: {self.name.title()}')

subject_name = 'Math'
new_obj = Faculty(subject_name)
new_obj2 = Semester(subject_name)
new_obj3 = Subject(subject_name)

new_obj3.course()
new_obj.course()
new_obj2.course()
print()


print('Hierarchical Inheritance:')   #HIERARCHICAL INHERITANCE
class Academic:   
    def __init__(self, name):
        self.name = name

    def courses(self):
        return f'{self.name} is a major course in CSE.'
    
class Lecturer(Academic):
    def courses(self):
        # overridden method
        return f'I will teach {self.name.title()}.'
 
class Student(Academic):
    def courses(self):
        # overridden method
        return f'{self.name.title()} is so fun.'

course_name = 'math'
person1 = Student(course_name)
print(person1.courses())

person2 = Lecturer(course_name)
print(person2.courses())


# ############
# #   Q3
# ############
print('Q3')
class User:
    def user_info(self):
        return "User Information!"
class Pass:
    def pass_info(self):
        return "All password is secrect!"
    
class Account:
    def __init__(self, user,password):
        self.__user = user
        self.__password = password

    #get method
    def get_pass(self):
        return self.__password
   
    #set method
    def set_password(self, password):
        self.__password = password
    # method overloading 
    def display(self, pin = None):
        if pin is not None:
            print(f'User: {self.__user}, \tPassword: {self.__password}, Pin: {pin}.')
        else:
            print(f'User: {self.__user}, \tPassword: {self.__password}.')

class System(User, Pass, Account):
    def all(self):
        print()
        print(self.user_info())
        print(self.pass_info())
        print(f'Pass: {self.get_pass()}')


user1 = Account('jerin00', 7689)
user1.display()

print("Pin-")
user1.display(123) #to show pin(set method)

user2 = System('richard', 5590)
user2.all()

    
 