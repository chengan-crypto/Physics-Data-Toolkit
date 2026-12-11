# Here I include some function
import numpy as np

# Reads numerical data from a file and returns it as a NumPy array.
def read_data(filename, delimiter=','): 
  data = np.genfromtxt(filename, dtype='float', delimiter=delimiter, skip_header=0)
  return data

# Generate evenly spaced numbers within a specified interval.
def linspace(start, stop, num_points):
    return np.linspace(start, stop, num_points)

# Save numerical data to a text file
# It is useful when using the same final python file,
# because it can transfer the raw data into a set of data fit the final file
def save_data(filename, data, delimiter=',', decimal_places=4):
  fmt_string = f'%.{decimal_places}e'
  np.savetxt(filename, data, delimiter=delimiter, fmt=fmt_string)

