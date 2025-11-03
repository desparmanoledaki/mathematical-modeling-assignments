# Import libraries
import matplotlib.pyplot as plt
import random

#-------------------------------------------------------------------------------
# Define the congruential generator
def Con_gen(a, b, M, Y_0, n) :
    Y = [Y_0]
    for i in range(1, n) :
        Yi = (a * Y[i - 1] + b) % M
        Y.append(Yi)
    Xi = [Yi / M for Yi in Y]
    return Xi

#-------------------------------------------------------------------------------
# Histogram of random numbers
def Histogram(X, n) :
    plt.hist(X, bins = 30, density = True)
    plt.title('Histogram of random numbers in [0,1] (using the generator)')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.show()

#-------------------------------------------------------------------------------
# Correlation of concecutive terms 
def Cor_concecutive_terms(X) :
    x = X[::2]
    y = X[1::2]
    length = min(len(x), len(y))
    x, y = x[:length], y[:length]
    plt.scatter(x, y, s = 20)
    plt.title('Correlation of concecutive terms (using the generator)')
    plt.xlabel('X_2k')
    plt.ylabel('X_2k+1')
    plt.show()
    
#-------------------------------------------------------------------------------
# Histogram and concecutive terms using library random of python
def Histogram_lib(X, n) :
    plt.hist(X, bins = 30, density = True)
    plt.title('Histogram of random numbers in [0,1] (using the library random)')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.show()

def Cor_concecutive_terms_lib(X) :
    x = X[::2]
    y = X[1::2]
    length = min(len(x), len(y))
    x, y = x[:length], y[:length]
    plt.scatter(x, y, s = 20)
    plt.title('Correlation of concecutive terms (using the library random)')
    plt.xlabel('X_2k')
    plt.ylabel('X_2k+1')
    plt.show()
    
#-------------------------------------------------------------------------------
# Print results
n = 1000
print('We used', n, 'points.')
X = []
for j in range(n) :
    i = random.uniform(0, 1)
    X.append(i)
Xi = Con_gen(453, 10, 213, 0, n)
Histogram(Xi, n)
Cor_concecutive_terms(Xi)
Histogram_lib(X, n)
Cor_concecutive_terms_lib(X)