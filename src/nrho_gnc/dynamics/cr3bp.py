from nrho_gnc import constants as c
import numpy as np

mu = c.MASS_MOON / (c.MASS_EARTH + c.MASS_MOON)

def cr3bp(t, state):
    """
    Computes the derivative of the state vector for the CR3BP

    Parameters:
    t     : float - Current time in [N.D]
    state : array - [x, y, z, vx, vy, vz] in [N.D]

    Returns:
    dstate_dt : [vx, vy, vz, ax, ay, az]
    stm_dt    : [6 x 6]
    """
    # Acquire derivative of state vector
    x, y, z, vx, vy, vz = state

    r1 = ((x + mu)**2 + y**2 + z**2)**0.5
    r2 = ((x - 1 + mu)**2 + y**2 + z**2)**0.5

    ax = 2*vy + x - (1-mu)/r1**3*(x+mu) - mu/r2**3*(x-1+mu)
    ay = -2*vx + y - (1-mu)/r1**3*y - mu/r2**3*y
    az = -(1-mu)/r1**3*z - mu/r2**3*z

    dstate_dt = np.array([vx, vy, vz, ax, ay, az])

    return dstate_dt

def cr3bp_A(state):
    """Calculate the 6x6 CR3BP system Jacobian"""

    x, y, z = state[0:3]

    r1 = np.sqrt((x + mu)**2 + y**2 + z**2)
    r2 = np.sqrt((x - 1 + mu)**2 + y**2 + z**2)

    Uxx = (
        1 - (1-mu)/r1**3 - mu/r2**3
        + 3*(1-mu)*(x+mu)**2/r1**5
        + 3*mu*(x-1+mu)**2/r2**5
    )

    Uxy = (
        3*y*(1-mu)*(x+mu)/r1**5
        + 3*mu*y*(x-1+mu)/r2**5
    )

    Uxz = (
        3*z*(1-mu)*(x+mu)/r1**5
        + 3*mu*z*(x-1+mu)/r2**5
    )

    Uyy = (
        1 - (1-mu)/r1**3 - mu/r2**3
        + 3*y**2*(1-mu)/r1**5
        + 3*mu*y**2/r2**5
    )

    Uyz = (
        3*y*z*(1-mu)/r1**5
        + 3*mu*y*z/r2**5
    )

    Uzz = (
        -(1-mu)/r1**3
        + 3*z**2*(1-mu)/r1**5
        - mu/r2**3
        + 3*mu*z**2/r2**5
    )

    A = np.array([
        [0,   0,   0,   1,  0,  0],
        [0,   0,   0,   0,  1,  0],
        [0,   0,   0,   0,  0,  1],
        [Uxx, Uxy, Uxz, 0,  2,  0],
        [Uxy, Uyy, Uyz, -2, 0,  0],
        [Uxz, Uyz, Uzz, 0,  0,  0]
    ], dtype=float)

    return A

def cr3bp_stm(t, augmented_state):
    """
    Calculate the CR3BP state and STM derivatives.

    augmented_state:
        [x, y, z, vx, vy, vz, Phi.flatten()]
    """

    # Extract the CR3BP state
    state = augmented_state[:6]

    # Extract and reshape the STM
    stm = augmented_state[6:].reshape(6, 6)

    # Calculate state derivative
    state_dot = cr3bp(t, state)

    # Calculate system Jacobian
    A = cr3bp_A(state)

    # Calculate STM derivative
    stm_dot = A @ stm

    # Combine state and STM derivatives
    return np.concatenate((state_dot, stm_dot.flatten()))