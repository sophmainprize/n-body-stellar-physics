# N-Body Stellar Dynamics

## Project Overview

This project develops a Python-based gravitational N-body simulation to investigate how gravitational interactions influence the dynamical evolution of stellar systems.

The project focuses on implementing and testing numerical methods for modelling gravitational interactions between multiple bodies, with particular attention to numerical accuracy, integration methods and conservation properties.

The long-term objective is to investigate:

**How do gravitational interactions influence the dynamical evolution of a stellar cluster, and how accurately can different numerical integration methods reproduce this evolution?**

## Current Progress

The project is currently in development.

### Week 1 — Two-Body Simulation

- Established initial conditions for a binary star system.
- Implemented Newtonian gravitational acceleration.
- Verified equal and opposite gravitational forces.
- Developed an explicit Euler integration scheme.
- Simulated and visualised a two-body orbit.
- Recorded positions and calculated the system's energy.
- Investigated energy drift associated with explicit Euler integration.
- Tested centre-of-mass conservation.

### Week 2 — General N-Body Simulation

- Extended the simulation to four interacting stars.
- Developed a general N-body gravitational acceleration calculator.
- Introduced gravitational softening to handle close encounters numerically.
- Implemented leapfrog kick-drift-kick integration.
- Simulated four stars over 10,000 timesteps.
- Recorded and visualised stellar trajectories.
- Verified centre-of-mass conservation, with a maximum displacement of approximately 8.97 × 10⁻¹⁵.

The current simulation is an idealised four-body system. Development towards a larger stellar cluster simulation is ongoing.

## Repository Structure

```text
n-body-stellar-dynamics/
│
├── notebooks/
│   ├── 01_initial_conditions.ipynb
│   └── 02_n_body_gravity.ipynb
│
├── src/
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

## Technologies and Libraries

- Python
- NumPy
- Matplotlib
- SciPy
- Pandas
- Jupyter Notebook
- Git and GitHub

## Current Physical and Numerical Methods

### Newtonian Gravity

The gravitational acceleration between two bodies is calculated using Newton's law of universal gravitation.

### Gravitational Softening

A softening parameter is introduced to prevent numerical singularities during close encounters.

### Numerical Integration

The project currently includes:
- Explicit Euler integration.
- Leapfrog integration.

Further integration methods will be implemented and compared as the project develops.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/n-body-stellar-dynamics.git
```

Navigate into the project directory:

```bash
cd n-body-stellar-dynamics
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

## Running the Simulation

The notebooks are numbered in the order they were developed:

1. `01_initial_conditions.ipynb` — initial conditions and two-body gravitational simulation.
2. `02_n_body_gravity.ipynb` — general N-body acceleration calculations, gravitational softening and four-body simulation.

Run the notebook cells in order to reproduce the calculations and visualisations.

## Project Development

The project is being developed incrementally, with each stage documented in:

`report/development_log.md`

The development log records the physical principles, programming methods, numerical tests, results and future objectives for each stage.

## Future Development

Planned work includes:

- Comparing Euler, RK4 and leapfrog integration methods.
- Investigating the effects of timestep size on numerical accuracy.
- Developing larger stellar systems.
- Introducing realistic cluster initial conditions.
- Investigating virial equilibrium.
- Analysing energy and angular momentum conservation.
- Exploring how particle number and initial conditions affect cluster evolution.
- Producing a final scientific report.

## Author

Soph Mainprize
Physics with Astrophysics MPhys student  
Newcastle University