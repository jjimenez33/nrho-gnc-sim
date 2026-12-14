import numpy as np

def rotating2inertial(state_rotating_ND, t_ND):
    """
    Rotates the state of the third fboyd from the rotating frame to the inertial frame with the
    same origin as in the rotating frame. 
    """

    omega_rn = 1;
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

    state_inertial_ND = R_RN @ state_rotating_ND

    return state_inertial_ND