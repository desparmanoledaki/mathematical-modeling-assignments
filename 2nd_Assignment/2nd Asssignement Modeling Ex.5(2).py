import numpy as np
import matplotlib.pylab as plt
from scipy.integrate import odeint
from numpy import array, linspace, meshgrid
import random

#stable and unstable subspaces
def stable_subspace(h):
    return -np.sqrt(2) * h

def unstable_subspace(h):
    return np.sqrt(2) * h

#anharmonic oscillator
def oscillator(y,t,epsilon):
    x,v=y
    dxdt=v
    dvdt=-x+epsilon*x**3
    return array([dxdt, dvdt])

#phase diagram
def phasediagram_with_quiver(sys, epsilon):
    xmin=-2 ; xmax=2; ymin=-2; ymax=2;
    plt.figure(figsize=(8, 8))
    # Plot stable and unstable subspaces
    h = np.linspace(-2,2,100)
    plt.plot(h, stable_subspace(h), label='Stable Subspace')
    plt.plot(h, unstable_subspace(h), label='Unstable Subspace')

    # Create a grid of points for the vector field
    x=linspace(xmin, xmax,20)
    y=linspace(ymin, ymax,20)
    X, Y = meshgrid(x, y)

    U = Y
    V = - X + epsilon * X ** 3
    normalization = np.sqrt (U ** 2 + V ** 2 ) + 1e-10
    U, V = U / normalization, V / normalization
    plt.quiver(X,Y,U,V)
    
    plt.xlabel(r'$x$')
    plt.ylabel(r'$v$')
    plt.title(f'Stable/Unstable Subspaces and Phase Diagram for ε={epsilon:.2f}')
    plt.legend()
    plt.grid()

    # Integrate ODEs for sample initial conditions
    t = linspace(0, 10, 500)
    initial_conditions = [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)]
    for y0 in initial_conditions:
        trajectory = odeint(sys, y0, t, args=(epsilon,))
        plt.plot(trajectory[:, 0], trajectory[:, 1])
    
    plt.show()
    
epsilon = random.uniform(0.01, 0.265)
phasediagram_with_quiver(oscillator, epsilon)   