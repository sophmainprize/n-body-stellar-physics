import numpy as np
from .gravity import calculate_accelerations


#euler
def euler_step(positions, velocities, masses, dt, G=1.0, epsilon=0.1):

    accelerations = calculate_accelerations(
        masses, positions, G, epsilon
    )

    new_positions = positions + velocities * dt

    new_velocities = velocities + accelerations * dt

    return new_positions, new_velocities


#rk4
def calculate_derivatives(positions, velocities, masses, G, epsilon):

    position_derivatives = velocities

    velocity_derivatives = calculate_accelerations(
        masses, positions, G, epsilon
    )

    return position_derivatives, velocity_derivatives


def rk4_step(positions, velocities, masses, dt, G=1.0, epsilon=0.1):

    # Stage 1
    k1_position, k1_velocity = calculate_derivatives(
        positions, velocities, masses, G, epsilon
    )

    # Stage 2
    k2_position, k2_velocity = calculate_derivatives(
        positions + 0.5 * dt * k1_position,
        velocities + 0.5 * dt * k1_velocity,
        masses, G, epsilon
    )

    # Stage 3
    k3_position, k3_velocity = calculate_derivatives(
        positions + 0.5 * dt * k2_position,
        velocities + 0.5 * dt * k2_velocity,
        masses, G, epsilon
    )

    # Stage 4
    k4_position, k4_velocity = calculate_derivatives(
        positions + dt * k3_position,
        velocities + dt * k3_velocity,
        masses, G, epsilon
    )

    # Combine all four stages
    new_positions = positions + (dt / 6) * (
        k1_position + 2*k2_position + 2*k3_position + k4_position
    )

    new_velocities = velocities + (dt / 6) * (
        k1_velocity + 2*k2_velocity + 2*k3_velocity + k4_velocity
    )

    return new_positions, new_velocities


#leapfrog
def leapfrog_step(positions, velocities, accelerations, masses,
                  dt, G=1.0, epsilon=0.1):

    # First half-step: update velocities
    half_step_velocities = (
        velocities + 0.5 * accelerations * dt
    )

    # Update positions
    new_positions = positions + half_step_velocities * dt

    # Calculate accelerations at the new positions
    new_accelerations = calculate_accelerations(
        masses, new_positions, G, epsilon
    )

    # Second half-step: complete velocity update
    new_velocities = (
        half_step_velocities + 0.5 * new_accelerations * dt
    )

    return new_positions, new_velocities, new_accelerations