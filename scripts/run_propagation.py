import matplotlib.pyplot as plt

from nrho_gnc.sim.propagate import propagate_orbit

t, y = propagate_orbit(n_periods=3)

plt.plot(y[0], y[1])
plt.xlabel("x (ND)")
plt.ylabel("z (ND)")
plt.title("NRHO, x-y view")
plt.show()