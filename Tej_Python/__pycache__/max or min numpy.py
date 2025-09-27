import numpy as np
set = np.array([1213,2314,2963,1234567890,19805,56239,987476,9897412,4687,792348])
x = 0
a = max(set)
for y in set:
    if y == a:
        set[x] = 0
    else:
        x += 1
print(set)