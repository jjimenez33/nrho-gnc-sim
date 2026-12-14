import matplotlib.pyplot as plt
import numpy as np

from nrho_gnc.sim.propagate import propagate_orbit
from nrho_gnc.orbit.scaling import dimensionalize_state
from nrho_gnc.orbit.transformations import cr3bp2mci
from nrho_gnc import constants as c

# Propagate NRHO
t_ND, state_rotating_ND = propagate_orbit(n_periods=5)

# Dimensionalize rotating-frame trajectory
state_rotating_DU = dimensionalize_state(state_rotating_ND, c.L_STAR, c.T_STAR)

# Transfrom rotating frame -> inertial frame
state_inertial_ND = np.zeros_like(state_rotating_ND)
for i in range(len(t_ND)):
    state_inertial_ND[:, i] = cr3bp2mci(state_rotating_ND[:, i], t_ND[i])

# Dimensionalize inertial trajectory
state_inertial_DU = dimensionalize_state(state_inertial_ND, c.L_STAR, c.T_STAR) 


# Plot trajectories
figure, axes = plt.subplots(1, 2, figsize=(14, 6))

# Barycenter-centered synodic frame
axes[0].plot(state_rotating_ND[0], state_rotating_ND[1],
             label="NRHO")

axes[0].scatter(0, 0, color="black", marker="x",
                s=60, label="Barycenter")

axes[0].annotate("Barycenter", (0, 0),
                 xytext=(8, 8), textcoords="offset points")

axes[0].set_title("NRHO: Barycenter-Centered Synodic Frame")
axes[0].set_xlabel("X (N.D)")
axes[0].set_ylabel("Y (N.D)")
axes[0].grid(True)
axes[0].legend()
axes[0].axis("equal")

# Moon-centered inertial frame
axes[1].plot(state_inertial_DU[0], state_inertial_DU[2],
             label="NRHO")

axes[1].scatter(0, 0, color="gray", marker="o",
                s=100, label="Moon")

axes[1].annotate("Moon", (0, 0),
                 xytext=(8, 8), textcoords="offset points")

axes[1].set_title("NRHO: Moon-Centered Inertial Frame")
axes[1].set_xlabel("X (km)")
axes[1].set_ylabel("Z (km)")
axes[1].grid(True)
axes[1].legend()
axes[1].axis("equal")

plt.tight_layout()
plt.show()