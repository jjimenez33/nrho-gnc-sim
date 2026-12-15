import numpy as np

def rk4_step(dynamics, t, state, dt, *args):
    """
    Advance a system one fixed timestep using RK4.
    """

    state = np.asarray(state, dtype=float)

    k1 = np.asarray(dynamics(t, state, *args))
    k2 = np.asarray(dynamics(t + dt/2, state + dt*k1/2, *args))
    k3 = np.asarray(dynamics(t + dt/2, state + dt*k2/2, *args))
    k4 = np.asarray(dynamics(t + dt, state + dt*k3, *args))

    return state + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)