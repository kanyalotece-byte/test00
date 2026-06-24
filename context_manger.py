#Context Managers
with open("file.txt", "r") as f:
    data = f.read()
# file closed automatically here


#Building your own — with classes
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):          # runs at "with" → setup
        self.f = open(self.filename, "r")
        return self.f             # what "as f" receives

    def __exit__(self, exc_type, exc_val, exc_tb):  # runs after block → cleanup
        self.f.close()
        return False  
                # False = re-raise the exception
                # True  = suppress it silently           
with FileManager("file.txt") as f:
    data = f.read()

#Building your own — with @contextmanager

from contextlib import contextmanager

@contextmanager
def file_manager(filename):
    f = open(filename, "r")
    try:
        yield f          # everything before yield = __enter__
    finally:
        f.close()        # everything after yield = __exit__

with file_manager("file.txt") as f:
    data = f.read()