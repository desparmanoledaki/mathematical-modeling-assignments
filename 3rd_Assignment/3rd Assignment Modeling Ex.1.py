import numpy as np
import matplotlib.pyplot as plt
import random

#-------------------------------------------------------------------------------
# Logistic Model
def N(N_0, r, t, K):
    return K / (1 + ((K - N_0) / N_0) * np.exp(- r * t))
#-------------------------------------------------------------------------------
# Plot the graph
def graph_LG(N):
    t = np.linspace(0, 12, 200)
    plt.figure(figsize = (15, 12))
    
    # Initial conditions
    r_values = [random.uniform(0.1, 2) for _ in range(3)]
    for _ in range(3):
        N_0 = random.uniform(0.1 , 1)
        for r in r_values:
            K = 1 
            y = N(N_0, r, t, K)
            plt.plot(t, y, label=f"r={r:.2f}, N0={N_0:.2f}")
    plt.title('Logistic Model', fontsize = 15)
    plt.xlabel('Time (t)', fontsize = 15)
    plt.ylabel('Population N(t)', fontsize = 15)
    plt.legend()
    plt.grid()
    plt.show()
    
#-------------------------------------------------------------------------------
# Print the results
graph_LG(N)