#functions are objects
#@decorator is literally just shorthand for greet = decorator(greet).


import functools



def decorator(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper
#*args → catches extra positional arguments as a tuple
#**kwargs → catches extra keyword arguments as a dict

def decorator2(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        print("never before")
        result = func ( *args,**kwargs)
        print('or after')
        return result
    return wrapper
    

def greet(x , y , z):
    print("hello",x)
    print (y, 'loves',z)

greet = decorator2(greet)  # manual wrapping
#greet()

print('\n',greet.__name__,'\n') # greet — without @wraps it would print "wrapper"

@decorator
def t():
    print ('wiw')


print("\n",t.__name__,'\n')  


greet('a' , 'b' ,'c')
# before
# hello
# after

def repeat(n):
    def decorator3(func):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
                print('test')
        return wrapper
    return decorator3

@repeat(9)
def greet():
    print("yo")

greet()
# hello
# hello
# hello