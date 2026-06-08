#starting point of numpy
import numpy as np
arr=np.array([2,3,4,5])
arr2=np.array([5,4,3,2])
summ=(sum(arr+arr2))
print(summ)

#Diagonal matrix
import numpy as np
arr=np.eye(3)
print(arr)
 
 #datatype
import numpy as np
arr=np.array([2,3,4,5])
print(arr.dtype)

#statictic
import numpy as np
arr=np.array([2,3,4,5])
print(arr.mean())
print(arr.max())
print(arr.min())
print(arr[arr>2])
print(arr[arr<4])

#
import numpy as np
arr=np.array([2,3,4,5])
print(arr+4)
