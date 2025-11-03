from scipy.integrate import odeint
from numpy import array, linspace, meshgrid
import matplotlib.pylab as plt          

# System (a)
def a_system(y, t):
    x1, x2 = y
    dx1dt = 2 * x1 - x2
    dx2dt = 5 * x1 - 4 * x2
    return array([dx1dt, dx2dt])

# System (b)
def b_system(y, t):
    x1, x2 = y
    dx1dt = x1 - 5 * x2
    dx2dt = x1 - x2
    return array([dx1dt, dx2dt])

# System (c)
def c_system(y, t):
    x1, x2 = y
    dx1dt = 2 * x1 + x2
    dx2dt = -x1 + x2
    return array([dx1dt, dx2dt])

#phase diagram
def phasediagram_with_quiver(sys):
    xmin=-10 ; xmax=10; ymin=-10; ymax=10;
    plt.figure(figsize=(8, 8))
    plt.xlabel(r'$x_1$')
    plt.ylabel(r'$x_2$')
    plt.title('Phase Diagram', fontsize=20)
    
    plt.axis([xmin, xmax, ymin, ymax])
    plt.grid(alpha=0.3)

    x=linspace(xmin, xmax,20)
    y=linspace(ymin, ymax,20)
    X, Y = meshgrid(x, y)
    U, V = sys([X, Y], 0)
    plt.quiver(X, Y, U, V)

    # Integrate ODEs for sample initial conditions
    t = linspace(0, 10, 500) 
    initial_conditions = [(-3, -3), (-3, 3), (3, -3), (3, 3), (0, 0)]
    for y0 in initial_conditions:
        trajectory = odeint(sys, y0, t)
        plt.plot(trajectory[:, 0], trajectory[:, 1])

    plt.show()

# Choice of the system
print("Choose the system:")
print("a) x1' = 2x1 - x2, x2' = 5x1 - 4x2")
print("b) x1' = x1 - 5x2, x2' = x1 - x2")
print("c) x1' = 2x1 + x2, x2' = -x1 + x2")

sys_choice=input("Enter a, b, or c: ")

if sys_choice == 'a':
    phasediagram_with_quiver(a_system)
elif sys_choice == 'b':
    phasediagram_with_quiver(b_system)
elif sys_choice == 'c':
    phasediagram_with_quiver(c_system)
else:
    print("Invalid choice")