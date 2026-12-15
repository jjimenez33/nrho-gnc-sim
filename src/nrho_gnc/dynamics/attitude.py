import numpy as np
from nrho_gnc import constants as c



def attitude_state(t, state, J, J_inv, torque_func=None):
    """
    Rigid-body attitude dynamics (Euler's equations) + quaternion kinematics.

    Parameters:
    t           : float - current time [s]
    state       : array - [wx, wy, wz, q0, q1, q2, q3]  (body rates [rad/s], scalar-first quaternion)
    J           : (3,3) inertia matrix [kg m^2], body frame
    J_inv       : (3,3) inverse of J (precomputed)
    torque_func : callable(t, state) -> (3,) external/control torque [N m], body frame

    Returns:
    dstate_dt : [wdot_x, wdot_y, wdot_z, q0dot, q1dot, q2dot, q3dot] 
    """
    w   = np.asarray(state[0:3])
    q_v = np.asarray(state[4:7])
    q0  = state[3]

    tau = np.zeros(3) if torque_func is None else torque_func(t, state)

    # Euler Rigid Body Dynamics in Vector Form
    w_dot = J_inv @ (tau - np.cross(w, J @ w))

    # Quaternion kinematics
    q0_dot  = 0.5 * (np.dot(-q_v, w))
    q_v_dot = 0.5 * (q0*w + np.cross(q_v, w))

    return np.concatenate((w_dot, [q0_dot], q_v_dot))