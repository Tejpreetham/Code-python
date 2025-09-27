import numpy as np
n = np.array([1,3,54,132,76,7,765,546,4785,4786,48569,845,1454,541,123456789])
e = 0
o = 0
en = n[1::2]
on = n[::2]
for x in on:
    o += x
for y in en:
    e += y
print(o,e)