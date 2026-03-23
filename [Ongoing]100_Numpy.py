import numpy as np
from PIL.ImageChops import constant

#IMP INFD
n1 = np.random.random(10)  #creates array with 10 random numbers between 0 and 1
n11 = np.random.randn(10)  #does the same following a normal distribution
n111 = np.random.randint(0,10,10)  #creates a array with 10 random INTEGER number between 2 user defined boundaries
n1111 = np.random.shuffle(n111) #shuffles array
n12 = np.linspace(0,10,5)  #creates a array of size 5 with evenly spaced numbers between the defined boundaries
n13 = np.random.choice(n1)  #chooses a random value from list,array
#### 1. Import the numpy package under the name `np` (★☆☆)
import numpy as np

#### 2. Print the numpy version and the configuration (★☆☆)
# print(np.__version__, np.show_config(), sep = '\n')
print(np.__version__)

#### 3. Create a null vector of size 10 (★☆☆)
n1 = np.zeros(10)

#### 4. How to find the memory size of any array (★☆☆)
print("Number of Elements : ", n1.size)
print("Memory Allocation of each item in bytes : ",n1.itemsize)
print(f"Total Memory allocated to the array : {n1.size*n1.itemsize} bytes")

#### 5. How to get the documentation of the numpy add function from the command line? (★☆☆)
print(np.info(np.add))
#### 6. Create a null vector of size 10 but the fifth value which is 1 (★☆☆)
n2 = np.zeros(10)
n2[4] = 5
print(n2)
#### 7. Create a vector with values ranging from 10 to 49 (★☆☆)
n3 = np.arange(10,50)
print(n3)
#### 8. Reverse a vector (first element becomes last) (★☆☆)
n4 = n3[::-1]
print(n4)
#### 9. Create a 3x3 matrix with values ranging from 0 to 8 (★☆☆)
n4 = np.arange(0,9).reshape(3,3)
print(n4)
#### 10. Find indices of non-zero elements from [1,2,0,0,4,0] (★☆☆)
n4 = [1,2,0,0,4,0]
n44 = [n4.index(i) for i in n4 if i != 0 ]
print(n44)
#ALTERNATE
print(np.nonzero(n4)[0].tolist())
#### 11. Create a 3x3 identity matrix (★☆☆)
n5 = np.eye(3,3)
print(n5)

#### 12. Create a 3x3x3 array with random values (★☆☆)
n55 = np.random.randint(0,10,27).reshape(3,3,3)

#### 13. Create a 10x10 array with random values and find the minimum and maximum values (★☆☆)
n45 = np.random.random(100).reshape(10,10)
print(n45.min(), n45.max(),sep='\n')
#### 14. Create a random vector of size 30 and find the mean value (★☆☆)
n46 = np.random.randn(10)
print(n46.mean())
#### 15. Create a 2d array with 1 on the border and 0 inside (★☆☆)
n47 = np.ones(30).reshape(6,5)
n47[1:-1,1:-1] = 0
print(n47)
#### 16. How to add a border (filled with 0's) around an existing array? (★☆☆)
print(np.pad(n47,1,'constant'))
#### 17. What is the result of the following expression? (★☆☆)
print(0 * np.nan)
print(np.nan == np.nan)
print(np.inf > np.nan)
print(np.nan - np.nan)
print(np.nan in set([np.nan]))
print(0.3 == 3 * 0.1)
#### 18. Create a 5x5 matrix with values 1,2,3,4 just below the diagonal (★☆☆)
print(np.diag(1 + np.arange(4), k = -1))

#### 19. Create a 8x8 matrix and fill it with a checkerboard pattern (★☆☆)
n22 = np.zeros(8,8)
n22[1::2,::2] = 1
n22[::2, 1::2] = 1
print(n22)

#### 20. Consider a (6,7,8) shape array, what is the index (x,y,z) of the 100th element? (★☆☆)
n222 = np.ones(6,7,8)
print(np.unravel_index(99,(6,7,8)))
#### 22. Normalize a 5x5 random matrix (★☆☆)