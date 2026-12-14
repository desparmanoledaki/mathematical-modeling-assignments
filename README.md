# Mathematical Modeling (Assignments)

This repository contains my solutions for the three assignments of the **Mathematical Modeling** university course (Fall 2024, 3rd year). The assignments cover differential equations, dimensional analysis, classical mechanics, dynamical systems, population models and Monte Carlo methods, combining analytical solutions with numerical simulations in Python.

The assignments were written in **LaTeX** and each received a grade of **10/10**. Both the solutions (PDF) and the Python code are available in this repository.

### 📂 Repository Structure

| Folder | Contents |
| --- | --- |
| `1st_Assignment/` | Report, code and figure for ODEs, dimensional analysis and chemical reactions |
| `2nd_Assignment/` | Report, code and phase diagrams for mechanics and dynamical systems |
| `3rd_Assignment/` | Report, code and figures for population models and Monte Carlo methods |

### 1️⃣ Assignment 1: Differential Equations & Dimensional Analysis

* **Solving ODEs:** First-order linear equations (integrating factor), Bernoulli equations, and second-order equations with constant coefficients (variation of parameters, undetermined coefficients, resonance).
* **Atomic bomb blast wave:** Using dimensional analysis and the **Buckingham Pi theorem** to derive how the radius of the shock wave grows with time, `r ∝ t^(2/5)`.
* **Von Bertalanffy growth model:** Analysis of a species' biomass growth, `dm/dt = a·x² − b·x³`.
* **Chemical reaction model:** Modeling the reactant concentration `dC/dt = λC_in − λC − p(C)` for first- and second-order reactions, solved numerically with the **midpoint scheme** for different consumption rates β.

### 2️⃣ Assignment 2: Mechanics & Dynamical Systems

* **Cylindrical coordinates:** Derivation of velocity, acceleration, the Lagrangian and the **Euler–Lagrange equations** of motion.
* **Quadratic potential:** Solving the harmonic oscillator `V(x) = ½kx²` with initial conditions.
* **Exponential potential:** Finding the equilibrium of `V(x) = −Ax·e^(−ax)`, analyzing small oscillations with a Taylor expansion and computing their period.
* **Linear dynamical systems:** Classifying equilibria through eigenvalues (**saddle, center, stable focus**) and drawing their **phase diagrams**.
* **Anharmonic oscillator:** `ẍ = −x + εx³`, finding the equilibria, the stable/unstable subspaces and phase portraits for different values of ε.

### 3️⃣ Assignment 3: Population Models & Monte Carlo Methods

* **Continuous logistic model:** Analytical solution of `dN/dt = rN(1 − N/K)` and plots for different initial populations and growth rates.
* **Discrete logistic model:** Non-dimensionalization and simulation of `x_{t+1} − x_t = r·x_t(1 − x_t)`, showing **period doubling** (2-cycle near r ≈ 3, 4-cycle near 3.45, 8-cycle near 3.54) and **chaos** (e.g. r = 3.7).
* **Buffon's needle problem:** Deriving the crossing probability for short and long needles, and estimating **π** by simulation.
* **Random number generators:** Building a **linear congruential generator** and comparing it with Python's Mersenne Twister through histograms and correlation of consecutive terms.

### 🛠️ Technologies Used

* **Python 3.x**
* **NumPy:** For numerical computations and arrays.
* **SciPy (`odeint`, `solve_ivp`):** For solving systems of differential equations.
* **Matplotlib:** For plots, phase diagrams and vector fields.
* **LaTeX:** For writing the reports.

### 📊 Key Takeaways

* The **continuous** logistic model always converges smoothly to the carrying capacity, while the **discrete** model can oscillate or become chaotic depending on r.
* Simple numerical schemes (midpoint method, `odeint`) confirm and visualize the analytical results.
* Deterministic random number generators can show hidden patterns, which matters for Monte Carlo simulations.

### ▶️ How to Run

```bash
pip install numpy scipy matplotlib
python "3rd_Assignment/3rd Assignment Modeling Ex.2.py"
```
