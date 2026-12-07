"""Deterministic subset of CS4620J NB4 cs4620j/envs.py.

BlockingMaze and ShortcutMaze follow Sutton & Barto, Reinforcement Learning:
An Introduction, 2nd ed., Examples 8.2–8.3. A time limit resets the episode
but never the global clock. Actions retain NB4's up/right/down/left order.
"""
from collections import deque

import numpy as np

DEPTHS = (0, 2, 4, 6, 8)
DELTAS = ((-1, 0), (0, 1), (1, 0), (0, -1))


class GridWorld:
    """Sparse deterministic GridWorld adapted from CS4620J NB4."""

    def __init__(self, layout, *, after=None, change_step=None, max_ep_steps=250,
                 trap_cells=(), new_gate=None):
        self.layouts = (tuple(layout), tuple(layout if after is None else after))
        self.rows, self.cols = len(layout), len(layout[0])
        self.n_states, self.n_actions = self.rows * self.cols, 4
        self.start = "".join(layout).index("S")
        self.goal = "".join(layout).index("G")
        self.change_step, self.max_ep_steps = change_step, max_ep_steps
        self.trap_states = frozenset(r * self.cols + c for r, c in trap_cells)
        self.new_gate = None if new_gate is None else new_gate[0] * self.cols + new_gate[1]
        self.transitions = np.stack([self._transitions(grid) for grid in self.layouts])
        gr, gc = divmod(self.goal, self.cols)
        self.distance = np.array([abs(i // self.cols - gr) + abs(i % self.cols - gc)
                                  for i in range(self.n_states)])
        self.d_max = int(self.distance.max())
        self.total_steps = 0
        self.reset()

    def _transitions(self, grid):
        table = np.empty((self.n_states, 4), dtype=int)
        for state in range(self.n_states):
            r, c = divmod(state, self.cols)
            for a, (dr, dc) in enumerate(DELTAS):
                nr, nc = r + dr, c + dc
                legal = 0 <= nr < self.rows and 0 <= nc < self.cols and grid[nr][nc] != "#"
                # NB4 permits exiting a newly blocked cell on the switch step.
                table[state, a] = nr * self.cols + nc if legal else state
        return table

    def phase(self, elapsed):
        return int(self.change_step is not None and elapsed >= self.change_step)

    def reset(self, seed=None):
        self.s, self.episode_steps = self.start, 0
        return self.s, {}

    def step(self, action):
        self.s = int(self.transitions[self.phase(self.total_steps), self.s, action])
        self.total_steps += 1
        self.episode_steps += 1
        ended = self.s == self.goal
        return self.s, float(ended), ended, self.episode_steps >= self.max_ep_steps and not ended, {}

    def shortest_path(self, phase=0):
        parents = {self.start: None}
        queue = deque([self.start])
        while queue:
            s = queue.popleft()
            if s == self.goal:
                path = []
                while s is not None:
                    path.append(s)
                    s = parents[s]
                return path[::-1]
            for successor in self.transitions[phase, s]:
                if successor not in parents:
                    parents[successor] = s
                    queue.append(successor)
        raise ValueError("Goal is unreachable")


def make_detour_maze(detour_depth):
    """Isomorphic 23-cell trees. The two cells east of S form the blind pocket.

    The unique solution travels west d times, north 10-d times and east
    10 times. On a cardinal grid away steps = (L - Manhattan(S,G))/2.
    Varying the start distance is mathematically necessary at fixed L.
    """
    if detour_depth not in DEPTHS:
        raise ValueError(f"Supported depths: {DEPTHS}")
    d = int(detour_depth)
    row = 10 - d
    grid = np.full((11, 11), "#")
    grid[0, :] = "."
    grid[:row + 1, 0] = "."
    grid[row, :d + 3] = "."
    grid[row, d], grid[0, 10] = "S", "G"
    env = GridWorld(["".join(line) for line in grid],
                    trap_cells=((row, d + 1), (row, d + 2)))
    path = env.shortest_path()
    assert len(path) - 1 == 20 and np.count_nonzero(np.diff(env.distance[path]) > 0) == d
    return env


def _changing(before, after, change, cap, new_gate):
    def layout(walls):
        grid = np.full((6, 9), ".")
        grid[3, list(walls)] = "#"
        grid[5, 3], grid[0, 8] = "S", "G"
        return ["".join(row) for row in grid]
    return GridWorld(layout(before), after=layout(after), change_step=change,
                     max_ep_steps=cap, new_gate=(3, new_gate),
                     trap_cells=[(r, c) for r in (4, 5) for c in (7, 8)])


def BlockingMaze(change_step=1000, max_ep_steps=400):
    """NB4 / Sutton & Barto Example 8.2. The right-hand gap closes."""
    return _changing(range(8), range(1, 9), change_step, max_ep_steps, 0)


def ShortcutMaze(change_step=3000, max_ep_steps=400):
    """NB4 / Sutton & Barto Example 8.3. A second gap opens on the right."""
    return _changing(range(1, 9), range(1, 8), change_step, max_ep_steps, 8)


def make_env(name):
    if name == "blocking":
        return BlockingMaze()
    if name == "shortcut":
        return ShortcutMaze()
    return make_detour_maze(int(name.removeprefix("d")))


if __name__ == "__main__":
    for depth in DEPTHS:
        maze = make_detour_maze(depth)
        print(f"d={depth}, BFS L*={len(maze.shortest_path()) - 1}")
        print("\n".join(maze.layouts[0]))
