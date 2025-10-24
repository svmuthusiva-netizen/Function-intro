def greet(name):
     print("Welcome to python with AI class: ",name)
greet("shiva,yokesh")
def greet1(name="SWIVEL"):
     print("Welcome to class",name)
greet1()


def stu_details(name,age,rollno,department):
     print("Name      :",name)
     print("Age       :",age)
     print("Rollno    :",rollno)
     print("Department:",department)
n=input("Enter the name: ")
a=int(input("Enter the age: "))
r=input("Enter the rollno: ")
d=input("Enter the department: ")
stu_details(n,a,r,d)

def list(fruits):
   print("List of fruits is ",fruits)
f=input("Enter the fruits: ").split()
list(f)
 

def add(a,b):
     return a+b
x=int(input("Enter a value : "))
y=int(input("Enter b value : "))
result=add(x,y)
print("results of addition :",result)

def sub():
     a=float(input("Enter a value: "))
     b=float(input("Enter b value: "))
     print(f"The subtraction result for a value is {a} and the b value is {b} and the result for a-b is {a-b}")
sub()


