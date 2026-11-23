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

### Week 3 — Numerical Integration Comparison

- Implemented three numerical integration methods: explicit Euler, fourth-order Runge–Kutta (RK4) and leapfrog.
- Developed a reusable RK4 integration function using four intermediate stages.
- Developed a reusable leapfrog kick-drift-kick integration function.
- Simulated the same four-star system using all three integration methods.
- Used identical initial conditions, timestep and simulation duration to ensure a consistent comparison.
- Recorded positions and velocities throughout each simulation.
- Compared stellar trajectories produced by the different integration methods.
- Quantified positional differences between the simulated trajectories.
- Developed a total energy calculation function incorporating kinetic energy and softened gravitational potential energy.
- Calculated total energy throughout each simulation.
- Compared energy conservation and calculated maximum relative energy errors.

#### Numerical Integration Results

The simulations used a timestep of 0.001 over a total duration of 10 time units, giving 10,000 integration steps.

The initial total energy was approximately -3.640135.

Maximum relative energy errors:

Explicit Euler: 57.0765% 
RK4: 0.0000441% 
Leapfrog: 0.1989%

RK4 demonstrated the smallest maximum energy deviation over the simulated interval, followed by leapfrog. Explicit Euler exhibited substantial energy drift.

The maximum positional difference between RK4 and leapfrog for Star 1 was approximately 4.245 × 10⁻⁵, demonstrating close agreement between their predicted trajectories.

These results demonstrate the importance of numerical integration method selection when modelling gravitational systems.

## Repository Structure

```text
n-body-stellar-dynamics/
│
├── notebooks/
│   ├── 01_initial_conditions.ipynb
│   ├── 02_n_body_gravity.ipynb
│   └── 03_integrator_comparison.ipynb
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

The gravitational acceleration between bodies is calculated using Newton's law of universal gravitation.

### Gravitational Softening

A softening parameter is introduced to prevent numerical singularities during close encounters.

The softened gravitational acceleration is calculated using:

\[
\mathbf{a}_i =
\sum_{j\ne i}
\frac{Gm_j\mathbf{r}_{ij}}
{(r_{ij}^{2}+\epsilon^{2})^{3/2}}
\]

### Numerical Integration

The project currently includes three numerical integration methods:

- Explicit Euler integration.
- Fourth-order Runge–Kutta (RK4) integration.
- Leapfrog kick-drift-kick integration (velocity Verlet).

These methods have been compared using trajectory evolution and energy conservation.

### Energy Conservation

The simulation calculates kinetic energy, softened gravitational potential energy and total energy.

Energy conservation is used to evaluate the numerical behaviour of the different integration methods.

## Installation

Clone the repository:

```bash
git clone https://github.com/sophmainprize/n-body-stellar-dynamics.git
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
3. `03_integrator_comparison.ipynb` — implementation and comparison of Euler, RK4 and leapfrog integration methods, including energy conservation analysis.

Run the notebook cells in order to reproduce the calculations and visualisations.

## Project Development

The project is being developed incrementally, with each stage documented in:

`report/development_log.md`

The development log records the physical principles, programming methods, numerical tests, results and future objectives for each stage.

## Future Development

Planned work includes:

- Developing a reusable and modular simulation engine.
- Investigating the effects of timestep size on numerical accuracy.
- Developing larger stellar systems.
- Introducing realistic cluster initial conditions.
- Investigating virial equilibrium and the virial theorem.
- Analysing energy and angular momentum conservation.
- Exploring how particle number and initial conditions affect cluster evolution.
- Comparing numerical integration methods over longer simulation durations.
- Producing a final scientific report.

## Author

Soph Mainprize

Physics with Astrophysics MPhys student

Newcastle University