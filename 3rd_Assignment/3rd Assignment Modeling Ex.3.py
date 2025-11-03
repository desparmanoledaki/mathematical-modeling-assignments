# Import libraries
import numpy as np

#-------------------------------------------------------------------------------
# Find the value of π for needles with z < D
# D = distance between parallel lines
# z = needle length
# x = distance from the needle's center to the closest line
# u = acute angle between the needle and the parallel lines
# N = number of needles

def Value_π(D, z, N) :
    inter = 0
    
    for _ in range(N):
        x = np.random.uniform(0, D / 2)
        u = np.random.uniform(0, np.pi / 2)
        if x <= z * np.sin(u) / 2:
            inter += 1
            
    if inter == 0:
        return float('inf')
    
    prob = inter / N    
    
    if z <= D :
        
        # Checks the computation for short needles
        
        pi_exact = (2 * z) / (prob * D)
        return f'For {N} needles, D={D:.2f} and z={z:.2f} the computation of π is {pi_exact}'
    
    elif z > D:        
        
        # Checks the computation for long needles 
        
        arcsin = np.arcsin(D / z)
        pi_exact = ((2 * z / (D * prob)) - (2 / (D * prob)) * ((z**2 - D**2)**0.5 + D * arcsin)) / (prob - 1)
        return f'For {N} needles, D={D:.2f} and z={z:.2f} the computation of π is {pi_exact}'
    
    else:
        return f"The distance between parallel lines and the needle's length are much different: for D={D:.2f} and z={z:.2f}"

#-------------------------------------------------------------------------------
# Values for the variables 
N = 1000000
D = np.random.uniform(1, 10)
z = np.random.uniform(1, 10)

#-------------------------------------------------------------------------------
# Print the results
print(Value_π(D, z, N))