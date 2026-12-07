"""Adapted from CS4620J NB4 cs4620j/envs.py (GridWorld and ChangingMaze).
Blocking/shortcut are Sutton & Barto, Reinforcement Learning, Examples 8.2–8.3.
Coordinates are zero-based; actions are up, right, down, left.
"""
from collections import deque

import numpy as np


class GridWorld:
    rows, cols = 6, 9
    n_states, n_actions = 54, 4
    start_state, goal_state = 48, 8
    deltas = ((-1, 0), (0, 1), (1, 0), (0, -1))

    def __init__(self, before, after=None, change_step=None, slip=0, cap=400):
        if not 0 <= slip <= 1:
            raise ValueError("slip must be a probability")
        self.walls = (set(before), set(before if after is None else after))
        self.change_step, self.slip, self.cap = change_step, slip, cap
        self.total_steps = 0
        self.rng = np.random.default_rng()
        self.moves = np.empty((2, self.n_states, 4), dtype=np.int32)
        for phase, walls in enumerate(self.walls):
            for s in range(self.n_states):
                r, c = divmod(s, self.cols)
                for a, (dr, dc) in enumerate(self.deltas):
                    nr, nc = r + dr, c + dc
                    valid = 0 <= nr < self.rows and 0 <= nc < self.cols and (nr, nc) not in walls
                    self.moves[phase, s, a] = nr * self.cols + nc if valid else s
        self.reset()

    def reset(self, seed=None):
        if seed is not None:
            self.rng = np.random.default_rng(seed)
        self.s, self.episode_steps = self.start_state, 0
        return self.s, {}

    def step(self, action):
        phase = int(self.change_step is not None and self.total_steps >= self.change_step)
        u = self.rng.random()
        offset = 1 if u < self.slip / 2 else -1 if u < self.slip else 0
        self.s = int(self.moves[phase, self.s, (action + offset) % 4])
        self.total_steps += 1
        self.episode_steps += 1
        terminal = self.s == self.goal_state
        return self.s, float(terminal), terminal, self.episode_steps >= self.cap and not terminal, {}

    def shortest_path(self, phase=0):
        parents = {self.start_state: None}
        queue = deque([self.start_state])
        while queue:
            s = queue.popleft()
            if s == self.goal_state:
                path = []
                while s is not None:
                    path.append(s)
                    s = parents[s]
                return path[::-1]
            for dest in self.moves[phase, s]:
                dest = int(dest)
                if dest not in parents:
                    parents[dest] = s
                    queue.append(dest)
        raise ValueError("Goal unreachable")


def barrier(cols):
    return {(3, c) for c in cols}


class BlockingMaze(GridWorld):
    def __init__(self, change_step=1000, cap=400):
        super().__init__(barrier(range(8)), barrier(range(1, 9)), change_step, cap=cap)


class ShortcutMaze(GridWorld):
    def __init__(self, change_step=3000, cap=400):
        super().__init__(barrier(range(1, 9)), barrier(range(1, 8)), change_step, cap=cap)


class StaticMaze(GridWorld):
    def __init__(self, cap=400):
        super().__init__(barrier(range(1, 9)), cap=cap)


class StochasticMaze(GridWorld):
    """NB4-style perpendicular slips on the static left-gate geometry."""
    def __init__(self, slip=0.2, cap=400):
        super().__init__(barrier(range(1, 9)), slip=slip, cap=cap)

