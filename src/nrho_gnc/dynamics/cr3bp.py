from nrho_gnc import constants as c

mu = c.MASS_MOON / (c.MASS_EARTH + c.MASS_MOON)

def cr3bp(t, state):
    """
    Computes the derivative of the state vector for the CR3BP

    Parameters:
    t     : float - Current time in [N.D]
    state : array - [x, y, z, vx, vy, vz] in [N.D]

    Returns:
    dstate_dt : [vx, vy, vz, ax, ay, az]
    """
    x, y, z, vx, vy, vz = state

    r1 = ((x + mu)**2 + y**2 + z**2)**0.5
    r2 = ((x - 1 + mu)**2 + y**2 + z**2)**0.5

    ax = 2*vy + x - (1-mu)/r1**3*(x+mu) - mu/r2**3*(x-1+mu)
    ay = -2*vx + y - (1-mu)/r1**3*y - mu/r2**3*y
    az = -(1-mu)/r1**3*z - mu/r2**3*z

    dstate_dt = [vx, vy, vz, ax, ay, az]

    return dstate_dt