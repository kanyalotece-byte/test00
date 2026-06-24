class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        

    def greet(self):
        print(f"Hi I'm {self.name}")
    def __add__(self,other):
        return (self.age + other.age)


class Student(Person):

    nbs=0
    avgs=0

    def __init__(self,name ,age,avg):
        super().__init__(name,age)
        self.avg=avg
        Student.avgs+=avg
        
        Student.nbs+=1

    def greet(self):
        super().greet()
        print('avg =',self.avg)

#Dunder methods
#define how your object behaves with built-in operations
    def __mul__(self,other):
        return (self.avg + other.avg)/2
    
#@property — access a method like an attribute
    @property
    def suc(self):
        return int (self.avg*100/self.age)
    

    
    @classmethod
    def get_all_avg(cls):
        return Student.avgs/Student.nbs
    
#Static method = just a regular function that lives inside a class.
#can't access to instant attributes (self.avg) bc it has no self

    @staticmethod
    def stat_whatever(x):
        return (Student.avgs+x)



G=Person('lmahi',21)
F=Person('MHYO',17)

G.greet()
F.greet()
print(f"{G.name} age is {G.age}")
print ('sum of there ages is :',F+G)

z=Student('zaki',19,10.7)
a=Student('aissa',20,14.5)
m=Student('mhyo',21,12.5)
print(a*z)

print(z.name ,":" , z.suc)
print(a.name ,":" , a.suc)
print(m.name ,":" , m.suc )
print('the avg of the groupe is :',Student.get_all_avg())
print (Student.stat_whatever(0))