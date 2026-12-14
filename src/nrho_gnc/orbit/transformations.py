import numpy as np
from nrho_gnc import constants as c

mu = c.MU_EARTHMOON

def cr3bp2mci(state_rotating_ND, t_ND):
    """
    Rotates the state of the third body from the CR3BP rotating frame 
    to the moon-centered inertial frame (MCI). 
    """

    omega_rn = 1.0
    alpha    = omega_rn * t_ND
    c = np.cos(alpha)
    s = np.sin(alpha)

    C_RN = np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ])

    Cdot_RN = np.array([
        [-s, -c, 0],
        [c,  -s, 0],
        [0,  0, 0]
    ])

    R_RN = np.block([
        [C_RN, np.zeros((3, 3))],
        [Cdot_RN, C_RN]
    ])

    # Shift origin from barycenter to Moon (position only)
    state_moon = np.array(state_rotating_ND, dtype=float)
    state_moon[0] -= (1.0 - mu)

    return R_RN @ state_moon
