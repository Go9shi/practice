from datetime import datetime


s = datetime.now()
input()
t = datetime.now()
o = t-s
print(o.seconds + o.microseconds*10**(-6))