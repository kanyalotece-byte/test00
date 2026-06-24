#List — ordered, mutable, any type:
l = [1, "hello", True]
l.append(4)
l.remove(1)
#print(l[1])        # 1


#Tuple — ordered, immutable ,fixed values:
t = (1, 2, 3)
t[0]        # 1
#t.append(3) # crash — immutable
#print(t)


#Set — unordered, no duplicates  (auto remove) , 1 type:
s = {1, 2, 3, 2}
s.add(4)
#print(s)    # {1, 2, 3} — duplicate removed)



#Dict — key/value pairs:
d = {"name": "mhyo", "age": 20}
d["name"]        # mhyo
#No — dict keys are unique, but values can duplicate:

d = {"name": "mhyo", "city": "mhyo"}  # same value, fine
d = {"name": "mhyo", "name": "zaki"}  # same key → second overwrites first
#print(d)  # {"name": "zaki"}


##When to use which:

#need order + modify → list []
#need order + no modify → tuple ()
#need uniqueness → set {}
#need key/value → dict {}


