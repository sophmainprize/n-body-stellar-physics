
import numpy as np

from .gravity import calculate_accelerations, calculate_total_energy

from .integrators import (
    euler_step,
    rk4_step,
    leapfrog_step
)


def run_simulation(
    masses,
    initial_positions,
    initial_velocities,
    dt,
    total_time,
    method="leapfrog",
    G=1.0,
    epsilon=0.1
):

    number_of_steps = int(total_time / dt)

    positions = initial_positions.copy()
    velocities = initial_velocities.copy()

    position_history = [positions.copy()]
    velocity_history = [velocities.copy()]
    energy_history = []

    accelerations = calculate_accelerations(
        masses, positions, G, epsilon
    )

    initial_energy = calculate_total_energy(
        masses, positions, velocities, G, epsilon
    )

    energy_history.append(initial_energy[2])

    for step in range(number_of_steps):

        if method == "euler":

            positions, velocities = euler_step(
                positions, velocities, masses, dt, G, epsilon
            )

        elif method == "rk4":

            positions, velocities = rk4_step(
                positions, velocities, masses, dt, G, epsilon
            )

        elif method == "leapfrog":

            positions, velocities, accelerations = leapfrog_step(
                positions, velocities, accelerations,
                masses, dt, G, epsilon
            )

        else:
            raise ValueError(
                "Method must be 'euler', 'rk4' or 'leapfrog'."
            )

        position_history.append(positions.copy())
        velocity_history.append(velocities.copy())

        current_energy = calculate_total_energy(
            masses, positions, velocities, G, epsilon
        )

        energy_history.append(current_energy[2])

    position_history = np.array(position_history)
    velocity_history = np.array(velocity_history)
    energy_history = np.array(energy_history)

    return position_history, velocity_history, energy_history
