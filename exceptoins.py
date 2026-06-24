#try → the code to attempt
#except → runs if an error happened
#else → runs if no error happened
#finally → runs always

try:
    f = open('/home/mhyo/Desktop/Pythonq/basics.py')
    #raise Exception
except FileNotFoundError  as e :
    print(e)
except Exception  :
    print('fuck')
else:
    print(f.read())
    f.close()
finally:
    print('I m here anyway')
#order metters more specific errors first


#custom exceptions
class InvalidAvgError(Exception):
    pass


def set_avg(val):
    if val > 20:
        raise InvalidAvgError(f"{val} is not valid")



try:
    set_avg(99)
except InvalidAvgError as e:
    print(e)





#2. Exception chaining
try:
    open("x.txt")
except FileNotFoundError as e:
    raise RuntimeError("failed to load config") from e
# shows both errors in traceback — original + new one







#raise alone inside an except block re-throws the original exception unchanged. Useful when you want to log but still let it crash normally.













