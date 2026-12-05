# N-Body Stellar Dynamics

## Project Overview

This project develops a Python-based gravitational N-body simulation to investigate how gravitational interactions influence the dynamical evolution of stellar systems.

The project focuses on implementing and testing numerical methods for modelling gravitational interactions between multiple bodies, with particular attention to numerical accuracy, integration methods and conservation properties.

The long-term objective is to investigate:

**How do gravitational interactions influence the dynamical evolution of a stellar cluster, and how accurately can different numerical integration methods reproduce this evolution?**

## Current Progress

### Week 1 — Initial Conditions and Two-Body Gravity

- Established initial conditions for a two-body gravitational system.
- Implemented Newtonian gravitational acceleration.
- Verified equal and opposite gravitational forces using Newton's third law.
- Developed an initial orbital simulation using explicit Euler integration.
- Investigated numerical energy drift and centre-of-mass conservation.

### Week 2 — Generalising to N-Body Systems

- Extended the simulation to multiple interacting stars.
- Implemented a generalised N-body gravitational acceleration calculator.
- Introduced gravitational softening to handle close particle interactions.
- Implemented leapfrog integration.
- Simulated a four-star gravitational system.
- Investigated centre-of-mass conservation.
- Visualised stellar trajectories.

### Week 3 — Numerical Integration Comparison

- Implemented explicit Euler, fourth-order Runge–Kutta (RK4) and leapfrog integration.
- Developed reusable timestep functions for each method.
- Compared the trajectories produced by different integration methods.
- Investigated numerical energy conservation.
- Analysed the accuracy and stability of each method for the four-star system.

Maximum absolute energy deviations over the simulation:

Euler: 2.07766
RK4: 0.00000161
Leapfrog: 0.00724045

These results demonstrate differences in numerical behaviour for the chosen initial conditions, timestep and simulation duration.

### Week 4 — Modular Simulation Engine

- Refactored gravitational calculations into a dedicated Python module.
- Moved Euler, RK4 and leapfrog integration routines into a separate module.
- Developed a reusable simulation engine capable of selecting between integration methods.
- Implemented automatic recording of position, velocity and energy histories.
- Tested all three integration methods through the new simulation engine.
- Validated the modular implementation against Week 3 results.
- Produced energy conservation comparison plots.

The refactored simulation reproduced the previous numerical results, providing a validation of the modular implementation.

## Numerical Methods

The project currently implements three numerical integration methods:

Explicit Euler: First-order integration method 
RK4: Fourth-order Runge–Kutta integration 
Leapfrog: Symplectic integration method 

The gravitational interactions are modelled using Newtonian gravity with a gravitational softening parameter to reduce numerical singularities during close particle encounters.

## Technologies and Libraries

- **Python** — primary programming language.
- **NumPy** — numerical calculations and array operations.
- **Matplotlib** — trajectory visualisation and numerical analysis.
- **Jupyter Notebook** — interactive development and testing.
- **Git and GitHub** — version control and project documentation.

## Repository Structure

```text
n-body-stellar-physics/
│
├── notebooks/
│   ├── 01_initial_conditions.ipynb
│   ├── 02_n_body_gravity.ipynb
│   ├── 03_integrator_comparison.ipynb
│   └── 04_simulation_engine.ipynb
│
├── src/
│   ├── __init__.py
│   ├── gravity.py
│   ├── integrators.py
│   └── simulation.py
│
├── results/
│   ├── plots/
│   └── data/
│
├── report/
│   └── development_log.md
│
├── tests/
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/sophiemainprize/n-body-stellar-physics.git
```

Navigate into the project directory:

```bash
cd n-body-stellar-physics
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required libraries:

```bash
pip install numpy matplotlib scipy pandas jupyter ipykernel
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

## Future Development

The next stages of development will focus on:

- Generating realistic stellar cluster initial conditions.
- Increasing the number of simulated stars.
- Investigating the virial theorem and virial equilibrium.
- Analysing energy and angular momentum conservation.
- Investigating the influence of particle number and timestep on numerical accuracy.
- Comparing the dynamical evolution of systems under different initial conditions.
- Developing a final scientific report documenting the methodology, results and conclusions.

## Project Aim

The overall aim is to develop a structured and scientifically validated computational framework for investigating gravitational N-body dynamics and the numerical methods used to model stellar systems.