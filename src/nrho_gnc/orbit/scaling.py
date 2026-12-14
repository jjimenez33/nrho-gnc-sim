import numpy as np

def dimensionalize_state(state_nd, L_star, T_star):
    """
    Convert dimensionless CR3BP state to dimensional state.

    State = [x, y, z, vx, vy, vz]
    """
    r_nd = state_nd[:3]
    v_nd = state_nd[3:]

    r = r_nd * L_star
    v = v_nd * L_star / T_star

    return np.concatenate((r, v))