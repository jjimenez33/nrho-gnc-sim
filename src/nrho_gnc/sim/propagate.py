import numpy as np
from scipy.integrate import solve_ivp
from nrho_gnc.dynamics.cr3bp import cr3bp, cr3bp_stm
from nrho_gnc.dynamics.attitude import attitude_state
from nrho_gnc.orbit.nrho import initial_state, period

def propagate_orbit(n_periods, x0=None, rtol=1e-12, atol=1e-12, n_points=2000):
    """Propagate the NRHO. Returns time (ND) and states, shape (6, N)."""
    if x0 is None:
        x0 = initial_state()
    t_final = n_periods * period()
    t_eval = np.linspace(0.0, t_final, n_points)
    sol = solve_ivp(
        cr3bp,
        (0.0, t_final),
        x0,
        method="DOP853",
        rtol = rtol,
        atol=atol,
        t_eval=t_eval
    )
    return sol.t, sol.y

def propagate_stm(n_periods, stm0=None, rtol=1e-12, atol=1e-12, n_points=2000):
    """Propagate the System Transition Matrix (STM)"""
    if stm0 is None:
        stm0 = np.eye(6)
    t_final = n_periods * period()
    t_eval = np.linspace(0.0, t_final, n_points)
    sol = solve_ivp(
        cr3bp_stm,
        (0.0, t_final),
        stm0,
        method="DOP853",
        rtol = rtol,
        atol=atol,
        t_eval=t_eval
    )
    return sol.t, sol.y


def propagate_attitude(t_final_s, x0, J, torque_func=None, rtol=1e-10, atol=1e-12, n_points=2000, max_step=10.0):
    """
    Propagate rigid-body attitude.
    t_final_s : final time [s]
    x0        : [wx, wy, wz, q1, q2, q3, q0]  (rad/s, scalar-last unit quaternion)
    Returns time [s] and states, shape (7, N).
    """
    x0 = np.asarray(x0, dtype=float)
    if x0.shape != (7,):
        raise ValueError(f"Attitude state must have 7 elements, got {x0.shape}")

    J_inv  = np.linalg.inv(J)
    t_eval = np.linspace(0.0, t_final_s, n_points)
    
    sol = solve_ivp(
        attitude_state,
        (0.0, t_final_s),
        x0,
        method="DOP853",
        args=(J, J_inv, torque_func),
        rtol = rtol,
        atol=atol,
        t_eval=t_eval,
        max_step=max_step
    )

    # renormalize quaternion to remove numerical drift
    sol.y[3:7] /= np.linalg.norm(sol.y[3:7], axis=0)
    return sol.t, sol.y
