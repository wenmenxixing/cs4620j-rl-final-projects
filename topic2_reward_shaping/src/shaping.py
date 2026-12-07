"""Fixed PBRS (Ng et al., 1999) and time-indexed PBRS (Devlin & Kudenko, 2012).

Functions operate on one transition per independent learner, using array
broadcasting. A stagnation event fires once per full goal-free window.
"""
import numpy as np

METHODS = ("sparse", "naive_dense", "fixed_pbrs", "blind_decay_pbrs",
           "naive_decay_pbrs", "adaptive_dyn_pbrs")
SPARSE, DENSE, FIXED, BLIND, NAIVE, STRICT = range(6)
GAMMA = 0.95
DECAY_RATE = 0.5 ** (1 / 250)
BETA_MIN = 0.0
RECOVERY = 0.05


def potential(env):
    return -env.distance / env.d_max


def advance_beta(method, beta, initial, since_goal, terminated, tau, eta, recover):
    since_goal = np.where(terminated, 0, since_goal + 1)
    decay = (since_goal > 0) & (since_goal % tau == 0)
    adaptive = (method == NAIVE) | (method == STRICT)
    updated = np.where(adaptive & decay, np.maximum(BETA_MIN, eta * beta), beta)
    updated = np.where(adaptive & recover & terminated, beta + RECOVERY * (initial - beta), updated)
    return np.where(method == BLIND, DECAY_RATE * beta, updated), since_goal


def shaping_reward(method, beta, beta_next, phi, next_phi, terminated, d_max, gamma=GAMMA):
    next_phi = np.where(terminated, 0., next_phi)
    strict = gamma * beta_next * next_phi - beta * phi
    naive = beta * (gamma * next_phi - phi)
    dense = beta * (1 + next_phi) / d_max
    return np.select([method == SPARSE, method == DENSE, method == NAIVE],
                     [0., dense, naive], default=strict)
