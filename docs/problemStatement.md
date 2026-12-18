# Problem Statement
## Context
 Autonomous navigation and station-keeping on the 9:2 NRHO is needed as cislunar traffic grows. Shimane et al. (2026) show that a camera-only filter with x-axis crossing control and unscented-transform targeting holds the orbit for a mean of 47.9 cm/s per year (95th percentile 62.5 cm/s) at the 180° burn location. In that study the spacecraft is a point mass: attitude is a fixed 15 arcsec camera error, burns are ideal impulses with random errors the filter does not see, and the spacecraft is assumed to generate no attitude-control impulses.
## Gap
A real spacecraft must point its camera at the Moon at specific true anomalies, orient its thrusters for the burn, absorb those slews in reaction wheels, and unload the wheels with thruster pulses. These share one attitude system and one propellant budget with the navigation and station-keeping the paper studies. No result I found shows whether the paper’s delta-v and its optimal burn location survive once these couplings are included, and the paper’s filter has no way to account for them.
## Objective
Build an open simulation that closes the loop between orbit estimation, attitude control and station-keeping, starting from a reproduction of the paper's Table 8 results, then add a rigid body attitude and wheel/thruster model with slews between imaging and burns, desaturation impulses computed from wheel state, and a filter that accounts for maneuver and desaturation uncertainty. Quantify what changes in yearly delta-v and navigation error, and identify a measurement and desaturation schedule that recovers the loss.
## Impact
1. An open-source program that flies a spacecraft around the NRHO with its navigation, attitude control and station-keeping all working together. It is checked by first reproducing a published result (Shimane et al., 2026).

2. How much fuel and navigation accuracy do we lose when we stop pretending the spacecraft is a single point? Existing studies ignore that the camera must be pointed, the wheels must absorb the turns, and the wheels must be unloaded with thruster pulses. This work puts those into the simulation and reports the difference in yearly delta-v.

3. A schedule for when to take images and unload the wheels, and a navigation filter that accounts for the resulting burns, aimed at recovering any delta-v lost.

The result helps designers of small NRHO spacecraft size their fuel and
choose their imaging schedule using numbers that include the attitude
system.

--------------------------------------------------------------------------------------------
*Notes: Autonomous Navigation and Station-Keeping on Near-Rectilinear Halo Orbits*
# Summary
    - Shimanee et al. show that a camera-only navigation filter plus x-axis crossing control can hold the 9:2 NRHO for a mean of 47.9 to 52.2 cm/s per year. The spacecraft is a point mass in the analysis: burns are ideal impulses with random errors, camera attitude is a fixed 15 arcsec error, and the spacecraft assumes no atittude control impulses.
# What problem is the paper trying to solve?
    - Spacecraft in the 9:2 NRHO orbit need small correction burns every revolution, because the orbit is unstable. Normally those burns depend on ground tracking. The authors ask whether a spacecraft can navigate with only a camera that images the moon, and still keep the orbit at a low propellant cost with no help from Earth.
# Why is it important?
    - Cislunar traffic is expected to grow
    - An onboard capability is a backup if communication fails
# How do they sovle the problem?
    - They build a simulation with:
        - Camera measurements: syntehtic Moon images are processed into a position fix
        - Extended kalman filter: uses only three images per revolution
        - Controller: x-axis crossing control, one burn per revolution near apolune
        - Monte Carlo testing: 100 runs of about 388 days each
    - Results:
        - 48 cms/s per year and about 62.5 cm/s at the 95th percentile at θ = 180 deg
        - Burn location matters
# Valuable Contribution I can make
    - Paper treats the spacecraft as a point mass, the camera just points at the Moon, burns are ideal impulses with random erors and the spacecraft assumes no attitude control impulses.
    - In a real spacecraft the camera must be pointed which means slewing
    - The thruster must be oriented for each burn
    - Reaction wheels perform the slews and momentum must be dumped by thruster pulses
    - My contribution is to put those into the loop and answer: How much does yearly delta-V and navigation accuracy change when attitude control, wheel desaturation and thruster execution are modeled physically, and what schedule and filter design recover the loss?
--------------------------------------------------------------------------------------------

# References:
[https://arxiv.org/pdf/2512.01182] Autonomous Navigation and Station-Keeping on Near-Rectilinear Halo Orbits
[https://www.merl.com/publications/docs/TR2023-128.pdf] High-Fidelity Simulation of Horizon-Based Optical Navigation with Open-Source Software
