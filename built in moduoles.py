'''

import math as m
#print(help(math))


x=10.3456
print(m.ceil(x))
print(m.floor(x))


x=-19
print(m.fabs(x))


from math import factorial as f
print(f(5))



import math
value=math.pow(10,2)

print(value)

x=1.3456
print(x)
print(f"{x:.3f}")
print("%.3f"%x)



import math

print(math.sqrt(25))



from math import gcd,lcm

print(gcd(10,20,30,40,50))

print(lcm(10,20,30))



from math import remainder

print(remainder(10,2))



import random as r

print(r.random())#it will print random value it will give values b\w the 0 to 1


print(r.randint(1,10)) #includes start and stop

print(r.randrange(2,10,2))#start stop step to print random even numbers stop value excluded

x=["john","raju","rani","raja"]
print(r.choice(x))


print(r.choices(x) #it will allow duplicates here k isnot mandatory

'''

import random as r
x=["john","raju","rani","raja"]
print(r.sample(x,2))#it will not allow duplicates k element is mandatory

x=[1,2,3,4,5]
r.shuffle(x)
print(x)

print(r.uniform(1,10))#here it will print the given range












































'''
import sys
print(help(sys))

print(sys.path)
print(sys.platform)


print(sys.version)

print(sys.modules.keys())

Pardhu
11:52 AM
print(help("modules"))

Pardhu
12:20 PM

import sys
print(help(sys))

print(sys.path)
print(sys.platform)


print(sys.version)

print(sys.modules.keys())

print(help("modules"))







import time

print(help(time))
print(time.gmtime(1000))

print(help(time.time))
print(time.time())
clock=time.ctime()
print(clock)
#print(time.strptime(clock,"%Y-%m-%d"))



from datetime import date,time

print(help(time))

d=date.today()

print(d)

print(help(date.strftime))
print(d.strftime("%d-%m-%y"))
print(d.strftime("%Y:%b:%d"))
print(d.strftime("%Y:%B:%d"))

Pardhu
12:32 PM

import sys
print(help(sys))

print(sys.path)
print(sys.platform)


print(sys.version)

print(sys.modules.keys())

print(help("modules"))
'''





'''
import time

print(help(time))
print(time.gmtime(1000))

print(help(time.time))
print(time.time())
clock=time.ctime()
print(clock)
#print(time.strptime(clock,"%Y-%m-%d"))
'''


'''
from datetime import date,time

print(help(time))

d=date.today()

print(d)

print(help(date.strftime))
print(d.strftime("%d-%m-%y"))
print(d.strftime("%Y:%b:%d"))
print(d.strftime("%Y:%B:%d"))





import datetime

#print(help(datetime))
full=datetime.datetime.now()
print(full)
print(full.date())




import time
print(help(time))

t=time.ctime()
print(t)

time.sleep(5)
print("hoiii")

'''
