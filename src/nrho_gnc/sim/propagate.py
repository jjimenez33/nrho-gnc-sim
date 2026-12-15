import numpy as np

from tqdm import tqdm
from nrho_gnc.sim.integrators import rk4_step
from nrho_gnc.dynamics.cr3bp import cr3bp, cr3bp_stm
from nrho_gnc.dynamics.attitude import attitude_state
from nrho_gnc.orbit.nrho import initial_state, period

def propagate_orbit(n_periods, dt, x0=None):
    """Propagate the NRHO. Returns time (ND) and states, shape (6, N)."""
    if x0 is None:
        x0 = initial_state()
    t_final = n_periods * period()
    n_steps = int(round(t_final / dt))

    if not np.isclose(n_steps * dt, t_final):
        raise ValueError(
            "dt must divide the final propagation time evenly."
        )

    times = np.arange(n_steps + 1) * dt
    states = np.zeros((6, n_steps + 1))
    states[:, 0] = x0   

    for k in tqdm(range(n_steps), desc="Propagating orbit"):
        states[:, k + 1] = rk4_step(
            cr3bp,
            times[k],
            states[:, k],
            dt,
        )
    return times, states

def propagate_stm(n_periods, dt, x0=None, stm0=None):
    """Propagate the CR3BP equations of motion AND System Transition Matrix (STM)"""
    if x0 is None:
        x0 = initial_state()

    if stm0 is None:
        stm0 = np.eye(6)

    x0 = np.asarray(x0, dtype=float)
    stm0 = np.asarray(stm0, dtype=float)

    y = np.concatenate((x0, stm0.flatten()))

    t_final = n_periods * period()
    n_steps = int(round(t_final / dt))

    if not np.isclose(n_steps * dt, t_final):
        raise ValueError(
            "dt must divide the final propagation time evenly."
        )

    times = np.arange(n_steps + 1) * dt
    states = np.zeros((6, n_steps + 1))
    stms = np.zeros((6, 6, n_steps + 1))

    states[:, 0] = x0
    stms[:, :, 0] = stm0

    for k in tqdm(range(n_steps), desc="Propagating STM"):
        y = rk4_step(
            cr3bp_stm,
            times[k],
            y,
            dt,
        )

        states[:, k + 1] = y[:6]
        stms[:, :, k + 1] = y[6:].reshape(6, 6)

    return times, states, stms


def propagate_attitude(t_final_s, x0_att, J, dt, torque_func=None):
    """
    Propagate rigid-body attitude.
    t_final_s : final time [s]
    x0        : [wx, wy, wz, q1, q2, q3, q0]  (rad/s, scalar-last unit quaternion)
    Returns time [s] and states, shape (7, N).
    """
    x0_att = np.asarray(x0_att, dtype=float)
    if x0_att.shape != (7,):
        raise ValueError(f"Attitude state must have 7 elements, got {x0_att.shape}")

    J_inv  = np.linalg.inv(J)

    n_steps = int(round(t_final_s / dt))

    if not np.isclose(n_steps * dt, t_final_s):
        raise ValueError(
            "dt must divide the final propagation time evenly."
        )

    times = np.arange(n_steps + 1) * dt
    states = np.zeros((7, n_steps + 1))

    states[:, 0] = x0_att
    
    for k in tqdm(range(n_steps), desc="Propagating attitude"):

        x = rk4_step(
            attitude_state,
            times[k],
            states[:, k],
            dt,
            J,
            J_inv,
            torque_func,
        )

        # renormalize quaternion to remove numerical drift
        x[3:7] /= np.linalg.norm(x[3:7])

        states[:, k + 1] = x

    return times, states
