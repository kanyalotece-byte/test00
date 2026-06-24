#they give the ability to custimize the functions (s.avg , s.avg=x , del s.avg) 
#_ in the start of the attribut is optional (preferd for other coders)

class Student:
    def __init__(self, avg):
        self._avg = avg       # _ means "don't touch directly"

    @property
    def avg(self):            # GETTER — runs on: s.avg
        return self._avg

    @avg.setter
    def avg(self, value):     # SETTER — runs on: s.avg = 15
        if value < 0 or value > 20:
            raise ValueError("avg must be between 0 and 20")
        self._avg = value
    

    @avg.deleter
    def avg(self):            # DELETER — runs on: del s.avg
        print("avg deleted")
        del self._avg


s = Student(12.5)
print(s.avg)     # 12.5  → getter
s.avg = 18       # → setter, validates first
s.avg = 25       # → raises ValueError
del s.avg        # → deleter
