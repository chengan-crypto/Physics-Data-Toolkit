# it's about how to draw a graph

# import numpy and matplotlib
import numpy as np
import matplotlib.pyplot as plt

# create an array of values starting at 0, ending at 4, using 5 values
x = np.linspace(0,4,1000)

# relationship between y and x
y = x**2

# label x and y
plt.xlabel('x')
plt.ylabel('y')

# give the plot a title
plt.title('graph_plot_1')

# make a plot of y versus x
plt.plot(x,y, label="line 1")

# show the label
plt.legend()

# save the figure as a png(must save first then show)
plt.savefig('graph_plot_1.png')

# display the plot
plt.show()
