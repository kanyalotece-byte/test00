import csv
import time

class business :
    def __init__(self,name,phone,adress):
        self.name=name
        self.adress=adress
        self.phone=phone

class adress:
    def __init__ (self,city,street):
        self.city=city
        self.street=street

businesses = []

class FileManager:
    def __init__(self, filename, mode='r'):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    # __exit__ is missing – file never closed!



def f1(p):
    
        for row in p:
            t=adress(row["city"],row["street"])
            yy=business(row["name"],row["phone"],t)
            businesses.append(yy)

def decorator(func):

    def wrapper(*args,**kwargs):
        try:
            s=time.time()
            kkk=func(*args,**kwargs)
            end=time.time()
            print(f"took {end - s:.5f}s")
        
        except Exception as e: 
            print(f"[ERROR] {e}")
            
        else :
            print("gone successfully")
            
        return kkk

    return wrapper

with FileManager('businesses.csv', 'r') as f:
    p = csv.DictReader(f)       
    f1=decorator(f1)
    f1(p)


    