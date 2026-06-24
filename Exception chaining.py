#try:
 #   open("x.txt")
#except FileNotFoundError as e:
 #   raise RuntimeError("failed to load config") from e
#from e shows both errors in traceback — original + new one
#from None only shows the new one (failed to load config )


def load():
    try:
        open("x.txt")
    except FileNotFoundError as e:
        raise    
        print("logged") # 

      # throws back up to whoever called load()

try:
    load()
except FileNotFoundError:
    print("caught here")   # caught by the outer try