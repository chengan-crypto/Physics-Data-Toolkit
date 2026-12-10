# how to calculate the mean and standard deviation

import numpy as np

# read from data.txt, which is a bunch of linear random data
data = np.genfromtxt("data.txt", dtype='float', delimiter=',', skip_header=1)

# get all the data from the first column
x = data[:, 0]

# calculate the mean and standard deviation of the values
mean = np.mean(x)
std = np.std(x)

# calculate the standard deviation on mean
N = len(x)
std_m = np.sqrt(1/(N-1))*std

# print the values
print(mean, std, std_m)