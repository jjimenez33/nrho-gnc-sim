import matplotlib.pyplot as plt
import numpy as np

from nrho_gnc.sim.propagate import propagate_orbit
from nrho_gnc.orbit.scaling import dimensionalize_state
from nrho_gnc.orbit.transformations import rotating2inertial
from nrho_gnc import constants as c

# Propagate NRHO
t_ND, state_rotating_ND = propagate_orbit(n_periods=5)

# Dimensionalize rotating-frame trajectory
state_rotating_DU = dimensionalize_state(state_rotating_ND, c.L_STAR, c.T_STAR)

# Transfrom rotating frame -> inertial frame
state_inertial_ND = np.zeros_like(state_rotating_ND)
for i in range(len(t_ND)):
    state_inertial_ND[:, i] = rotating2inertial(state_rotating_ND[:, i], t_ND[i])

# Dimensionalize inertial trajectory
state_inertial_DU = dimensionalize_state(state_inertial_ND, c.L_STAR, c.T_STAR) 

# Plot Trajectory in Barycenter-Centered (Synodic) Rotating Frame
figure, axes = plt.subplots(1, 2)

axes[0].plot(state_rotating_ND[0], state_rotating_ND[1])
axes[0].set_title("NRHO Barycenter-Centered Synodic Frame, x-y view (Dimensionless)")
axes[0].set_xlabel("X (N.D)")
axes[0].set_ylabel("Y (N.D)")
axes[0].grid(True)

axes[1].plot(state_rotating_DU[0], state_rotating_DU[1])
axes[1].set_title("NRHO Barycenter-Centered Synodic Frame, x-y view (Dimensional)")
axes[1].set_xlabel("X (km)")
axes[1].set_ylabel("Y (km)")
axes[1].grid(True)

plt.tight_layout()

# Plot Trajectory in Barycenter-Centered Inertial Frame
figure, axes = plt.subplots(1, 2)

axes[0].plot(state_inertial_ND[0], state_inertial_ND[1])
axes[0].set_title("NRHO Barycenter-Centered Inertial Frame, x-y view (Dimensionless)")
axes[0].set_xlabel("X (N.D)")
axes[0].set_ylabel("Y (N.D)")
axes[0].grid(True)

axes[1].plot(state_inertial_DU[0], state_inertial_DU[1])
axes[1].set_title("NRHO Barycenter-Centered Inertial Frame, x-y view (Dimensional)")
axes[1].set_xlabel("X (km)")
axes[1].set_ylabel("Y (km)")
axes[1].grid(True)

plt.tight_layout()


plt.show()