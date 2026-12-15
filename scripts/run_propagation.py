import matplotlib.pyplot as plt
import numpy as np
import yaml

from nrho_gnc import constants as c
from nrho_gnc.config_loader import load_spacecraft
from nrho_gnc.orbit.nrho import period
from nrho_gnc.orbit.scaling import dimensionalize_state
from nrho_gnc.orbit.transformations import cr3bp2mci
from nrho_gnc.sim.propagate import propagate_orbit, propagate_attitude

# Load Scenario
with open("configs/scenarios/tumble_test.yaml") as f:
    scn = yaml.safe_load(f)

sc = load_spacecraft("configs/baseline.yaml")
n_periods = scn["n_periods"]

# ----ORBIT---- #
t_ND, state_rotating_ND = propagate_orbit(n_periods=n_periods)

state_inertial_ND = np.zeros_like(state_rotating_ND)
for i in range(len(t_ND)):
    state_inertial_ND[:, i] = cr3bp2mci(state_rotating_ND[:, i], t_ND[i])
state_inertial_DU = dimensionalize_state(state_inertial_ND, c.L_STAR, c.T_STAR)


# ----ATTITUDE---- #
t_final_s = n_periods * period() * c.T_STAR
w0 = np.radians(scn["attitude_ic"]["rates_deg_s"])
q0 = np.array(scn["attitude_ic"]["quaternion"], dtype=float)
x0_att = np.concatenate((w0, q0))

t_att, x_att = propagate_attitude(
    t_final_s, x0_att, sc.inertia_kg_m2, n_points=5000, max_step=10.0
)
w_deg_s = np.degrees(x_att[0:3])
q = x_att[3:7]
t_att_hr = t_att / 3600.0


# Plot trajectories
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

x_moon = 1.0 - c.MU_EARTHMOON
axes[0].plot(state_rotating_ND[0], state_rotating_ND[2], label="NRHO")
axes[0].scatter(x_moon, 0, color="gray", s=100, label="Moon")
axes[0].set_title("NRHO: Synodic Frame (x–z)")
axes[0].set_xlabel("X (N.D)")
axes[0].set_ylabel("Z (N.D)")
axes[0].grid(True)
axes[0].legend()
axes[0].axis("equal")

axes[1].plot(state_inertial_DU[0], state_inertial_DU[2], label="NRHO")
axes[1].scatter(0, 0, color="gray", s=100, label="Moon")
axes[1].set_title("NRHO: Moon-Centered Inertial Frame (x–z)")
axes[1].set_xlabel("X (km)")
axes[1].set_ylabel("Z (km)")
axes[1].grid(True)
axes[1].legend()
axes[1].axis("equal")
plt.tight_layout()

# Plot attitude
fig2, ax2 = plt.subplots(2, 1, figsize=(10, 9), sharex=True)

for k, lbl in enumerate(["ωx", "ωy", "ωz"]):
    ax2[0].plot(t_att_hr, w_deg_s[k], label=lbl)
ax2[0].set_ylabel("Body rate (deg/s)")
ax2[0].legend()
ax2[0].grid(True)

for k, lbl in enumerate(["q0", "q1", "q2", "q3"]):
    ax2[1].plot(t_att_hr, q[k], label=lbl)
ax2[1].set_ylabel("Quaternion")
ax2[1].legend()
ax2[1].grid(True)

plt.show()