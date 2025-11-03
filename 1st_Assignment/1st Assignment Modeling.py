#Exercice 4
#(c)

#import libraries
import numpy as np
import matplotlib.pyplot as plt


#define initial conditions
C0_v=1
dConDt0=0

#time span and time change
t_start=0.0
t_end=10.0
dt=0.01

#different values bor b
b=np.linspace(0,2,11)

# midpoint scheme function
def midpoint(f,t,y,dt):
    k1=dt*f(t,y)
    k2=dt*f(t+dt/2,y+k1/2)
    return y+k2

#define the equations
def First_order_reaction(C,t,b):
    Con=C[0]
    dconDt=1-Con-b*Con
    return np.array([dconDt])

def Second_order_reaction(C,t,b):
    Con=C[0]
    dconDt=1-Con-b*Con**2
    return np.array([dconDt])
plt.figure(figsize=(14,7))

#solve the DE using th emidpoint scheme
for b in b:
    #restart the initial conditions
    t=t_start
    C0_1=np.array([C0_v])
    C0_2=np.array([C0_v])

    time=[t_start]
    CHistory1=[C0_v]
    CHistory2=[C0_v]

    while t<t_end:
       
        #solve the first order
        C0_1=midpoint(lambda t,C:First_order_reaction(C,t,b),t,C0_1,dt)
        CHistory1.append(C0_1[0])
        
        #solve the second order
        C0_2=midpoint(lambda t,C:Second_order_reaction(C,t,b),t,C0_2,dt)
        CHistory2.append(C0_2[0])
        
        #add time
        t+=dt
        time.append(t)
    
    #draw the function with respect time
    plt.plot(time, CHistory1, label=f'1st order,β={b:.1f}')
    plt.plot(time, CHistory2,'--', label=f'2nd order,β={b:.1f}')
plt.xlabel('Time(t)')
plt.ylabel('Concentration(C(t))')
plt.legend(loc='upper right')
plt.grid(True)
plt.show() 