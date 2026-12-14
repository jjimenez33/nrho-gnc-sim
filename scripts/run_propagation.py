import matplotlib.pyplot as plt

from nrho_gnc.sim.propagate import propagate_orbit
from nrho_gnc.orbit.scaling import dimensionalize_state
from nrho_gnc import constants as c

t_ND, state_ND = propagate_orbit(n_periods=3)
state_DU       = dimensionalize_state(state_ND, c.L_STAR, c.T_STAR)

figure, axes = plt.subplots(1, 2)

axes[0].plot(state_ND[0], state_ND[1])
axes[0].set_title("NRHO, x-y view (Dimensionless)")
axes[0].set_xlabel("X (N.D)")
axes[0].set_ylabel("Y (N.D)")
axes[0].grid(True)

axes[1].plot(state_DU[0], state_DU[1])
axes[1].set_title("NRHO, x-y view (Dimensional)")
axes[1].set_xlabel("X (km)")
axes[1].set_ylabel("Y (km)")
axes[1].grid(True)

plt.tight_layout()
plt.show()