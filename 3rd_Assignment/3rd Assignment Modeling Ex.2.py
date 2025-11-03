# Import Libraries
import numpy as np
import matplotlib.pyplot as plt

#-------------------------------------------------------------------------------
# Discrete Logistic Problem
def DLS(r, t_max) :
    x_t = [0.01]
    for i in range(t_max) :
        x_next = r * x_t[i] * (1 - x_t[i])
        x_t.append( x_next )
    return x_t

#-------------------------------------------------------------------------------
# Graph for different values of r
def graph(r_values, t_max):
    time = np.arange (t_max + 1)
    plt.figure(figsize  = (8 , 6) )
    for r in r_values :
        y = DLS(r, t_max)
        plt.plot(time, y, label=f'r={r}',)
    plt.title('Discrete Logistic Model', fontsize = 15)
    plt.xlabel('Time (t)', fontsize = 15)
    plt.ylabel('Population x_t', fontsize = 15)
    plt.legend()
    plt.grid()
    plt.show()
    
#-------------------------------------------------------------------------------
# Print results
t_max = 50
r_values = [0.5, 1.0, 2.0, 2.5]
bifurcation_r_values = [3.0, 3.45, 3.54, 3.7]
graph(r_values, t_max)
graph(bifurcation_r_values, t_max)
    