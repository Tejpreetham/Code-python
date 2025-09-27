import numpy as np
arr1 = np.array([[1,4,2,8],[9,2,5,7]])
arr2 = np.array([[12,24,42,58],[69,72,95,87]])
arr3 = np.array([[0,1,2,3],[4,5,6,7]])
c1 = 0
c2 = 0
while c1 + c2 != 4:
    arr3[c1,c2] = arr2[c1,c2] + arr1[c1,c2]
    if c2 == 3:
        c1 += 1
        c2 = 0
    else:
        c2 += 1
arr3[1,3] += 87
print(arr3)