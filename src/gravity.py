
import numpy as np


def calculate_accelerations(masses, positions, G=1.0, epsilon=0.1):
    number_of_stars = len(masses)
    accelerations = np.zeros_like(positions)

    for i in range(number_of_stars):
        for j in range(number_of_stars):
            if i == j:
                continue

            displacement = positions[j] - positions[i]
            distance_squared = np.dot(displacement, displacement)

            acceleration = (
                G * masses[j] * displacement
                / (distance_squared + epsilon**2)**1.5
            )

            accelerations[i] += acceleration

    return accelerations


def calculate_total_energy(masses, positions, velocities, G=1.0, epsilon=0.1):
    kinetic_energy = 0.5 * np.sum(
        masses[:, np.newaxis] * velocities**2
    )

    potential_energy = 0.0

    for i in range(len(masses)):
        for j in range(i + 1, len(masses)):
            displacement = positions[j] - positions[i]
            distance_squared = np.dot(displacement, displacement)

            potential_energy -= (
                G * masses[i] * masses[j]
                / np.sqrt(distance_squared + epsilon**2)
            )

    total_energy = kinetic_energy + potential_energy

    return kinetic_energy, potential_energy, total_energy
