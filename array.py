# it shows the calculation convenience of array

import numpy as np  

# this is our list of measurements
measurements = [32.7, 34.4, 33.3, 35.7, 35.1, 36.5, 32.6, 37.7, 34.9, 31.9]

# array can calculate each value in the list at the same time
a = np.array(measurements)

b = (a + 5)**2

# it print a list eventually
print(b)