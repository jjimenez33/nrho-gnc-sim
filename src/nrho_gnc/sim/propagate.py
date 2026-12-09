import numpy as np
from scipy.integrate import solve_ivp
from nrho_gnc.dynamics.cr3bp import cr3bp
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