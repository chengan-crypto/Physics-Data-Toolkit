# it includes an error bar compare to graph_plot_1

import numpy as np
import matplotlib.pyplot as plt

# read data from data.txt
data = np.genfromtxt("data_1.txt", dtype='float', delimiter=',', skip_header=0)

# get all data from the text
x = data[:, 0]
y = data[:, 1]
y_err = data[:, 2]

# make a plot of y-x with error bar
plt.errorbar(x, y, y_err, fmt='r.', label='line 1')

# plot the graph
plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph_plot_2")
plt.legend()
plt.show()