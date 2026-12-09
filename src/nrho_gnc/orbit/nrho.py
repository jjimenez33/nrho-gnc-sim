import numpy as np

# 1) NRHO: Set initial conditions
# Initial conditions for a 9:2 NRHO are provided by the following paper:
# "Transfers between Near Rectilinear Halo Orbits and Low Lunar Orbits"
#                   By Chelsea Thangavelu, 20218
# Initial Conditions [Non-dimensional Units (NU)]

_X0 = np.array([
    1.0221,  # x
    0.0,     # y
    -0.1821, # z
    0.0,     # vx
    -0.1033, # vy
    0.0,     # vz
])

_PERIOD = 1.5112

def initial_state() -> np.ndarray:
    return _X0.copy()

def period() -> float:
    return _PERIOD