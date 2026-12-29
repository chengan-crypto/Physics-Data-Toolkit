# It is a further graph_plot_3 python that includes the drawing of best-fit line,
# and determine chi-square and reduced chi-square, gradient, y-intercept
# and the uncertainty of gradient and y-intercept

import numpy as np
import matplotlib.pyplot as plt

# get data
data = np.genfromtxt("data_2.txt", dtype='float', delimiter=',', skip_header=0)

# give the value of x,y,std to each variables
x = data[:,0]
y = data[:,1]
std = data[:,2]

# w is useful when std of y is not the same for each value
w = 1/(std**2)

# calculate the value for the mean of w,wx,wy,wxy,wx^2,
# which will be used to get m and c
wm = np.sum(w)/len(w)
wxm = np.sum(w*x)/len(x)
wym = np.sum(w*y)/len(y)
wxym = np.sum(w*x*y)/len(x)
wx2m = np.sum(w*x**2)/len(x)

# caluculate the value for the mean of x^2 and x,
# which will be used to get uncertainty of m and c
x2m = np.sum(x**2)/len(x)
xm = np.sum(x)/len(x)

# calculate the value of m(gradient), and c(y-intercept)
m = (wm*wxym-wxm*wym)/(wm*wx2m-wxm**2)
c = (wym*wx2m-wxym*wxm)/(wm*wx2m-wxm**2)

# G is the value of Goodness-of-fit
G = np.sum(((m*x+c-y)/std)**2)

# draw the best-fit
x1 = np.linspace(min(x),max(x),1000)
y1 = x1*m+c

plt.xlabel('x') 
plt.ylabel('y')
plt.title('graph_plot_3')

# draw the error bar with "green x"
plt.errorbar(x, y, std, fmt='gx')

plt.plot(x1,y1,'b-',markersize=5)
plt.savefig('graph_plot_3.png')

plt.show()

std_m = np.sqrt(0.05**2/(len(std)*(x2m-xm**2)))
std_c = np.sqrt((0.05**2*x2m)/(len(std)*(x2m-xm**2)))

# print gradient, y-intercept, G(which is also called chi-square), and reduced chi-square
print("gradient is:", m)
print("y-intercept is:", c)
print("chi-square is:", G)
print("reduced chi-square is:", G/(len(std)-2))

# print uncertainty of m and c
print("standard deviation of m:", std_m)
print("standard deviation of c:", std_c)
