"""Run from final_project with python -m unittest discover -s tests -v."""
import unittest

import numpy as np

from src.agents import td_target, train
from src.experiments import design
from src.envs import BlockingMaze, DEPTHS, ShortcutMaze, make_detour_maze
from src.shaping import FIXED, NAIVE, STRICT, BLIND, GAMMA, advance_beta, potential, shaping_reward


class Sanity(unittest.TestCase):
    def test_bfs_geometry(self):
        for d in DEPTHS:
            e = make_detour_maze(d)
            p = e.shortest_path()
            self.assertEqual(len(p) - 1, 20)
            self.assertEqual(int(np.sum(np.diff(e.distance[p]) > 0)), d)
            self.assertEqual(len(e.trap_states), 2)
            self.assertTrue(set(p).isdisjoint(e.trap_states))
            self.assertEqual("".join(e.layouts[0]).count("#"), 121 - 23)

    def test_terminal_and_timeout(self):
        e = make_detour_maze(0)
        e.max_ep_steps = 1
        self.assertEqual(e.step(2)[1:4], (0., False, True))
        self.assertEqual(td_target(0., False, 2.), 2 * GAMMA)
        e.reset()
        self.assertEqual(e.total_steps, 1)
        e.s = e.shortest_path()[-2]
        self.assertEqual(e.step(1)[1:4], (1., True, False))
        self.assertEqual(td_target(1., True, 2.), 1.)

    def test_nb4_switch(self):
        for e, lengths in ((BlockingMaze(1), [10, 16]), (ShortcutMaze(1), [16, 10])):
            self.assertEqual([len(e.shortest_path(i)) - 1 for i in (0, 1)], lengths)
            e.step(0)
            e.reset()
            self.assertEqual(e.phase(e.total_steps), 1)
            e.s = e.new_gate + e.cols
            self.assertEqual(e.step(0)[0], e.new_gate)

    def test_telescope_common_path_and_schedule(self):
        env = make_detour_maze(8)
        phi = potential(env)
        self.assertEqual(phi[env.goal], 0.)
        self.assertTrue(np.all((phi >= -1.) & (phi <= 0.)))
        path = env.shortest_path()
        schedules = {}
        for method in (FIXED, NAIVE, STRICT, BLIND):
            beta, since, total = 1., 0, 0.
            schedules[method] = []
            for t, (s, ns) in enumerate(zip(path, path[1:])):
                done = ns == env.goal
                bn, since = advance_beta(method, beta, 1., since, done, 4, .5, False)
                schedules[method].append(float(bn))
                f = shaping_reward(method, beta, bn, phi[s], phi[ns], done, env.d_max)
                total += GAMMA ** t * f
                beta = bn
                residual = total + phi[path[0]] - GAMMA ** (t + 1) * beta * phi[ns]
                if method != NAIVE:
                    self.assertAlmostEqual(residual, 0., places=12)
            if method == NAIVE:
                self.assertGreater(abs(residual), 0.01)
        self.assertEqual(schedules[NAIVE], schedules[STRICT])
        self.assertEqual(float(shaping_reward(STRICT, 1., .5, -.3, -.9, True, 20)), .3)

    def test_recovery_and_stagnation(self):
        b, since = advance_beta(STRICT, 1., 1., 2, False, 3, .5, True)
        self.assertEqual((b, since), (.5, 3))
        self.assertEqual(advance_beta(STRICT, b, 1., since, False, 3, .5, True)[0], .5)
        self.assertAlmostEqual(advance_beta(STRICT, b, 1., since, True, 3, .5, True)[0], .525)

    def test_batch_independence_and_bookkeeping(self):
        configs = design("d8")[:3]
        a = train(make_detour_maze(8), configs, 2, 300)
        b = train(make_detour_maze(8), [configs[2]], 1, 300)
        for key in ("goals", "curve_shaped", "curve_greedy_length", "trap_visits", "threshold"):
            np.testing.assert_array_equal(a[key][2, 0], b[key][0, 0])
        np.testing.assert_array_equal(a["visits"].sum(axis=(0, 3)), np.full((3, 2), 300))
        np.testing.assert_array_equal(a["curve_goals"][:, :, -1], a["goals"])
        np.testing.assert_array_equal(a["shaped_return"][0], a["goals"][0])

    def test_dense_optimal_action_can_change(self):
        # At the walkable cell left of G, pressing UP repeats the state forever.
        env = make_detour_maze(8)
        neighbor = env.goal - 1
        self.assertEqual(env.transitions[0, neighbor, 0], neighbor)
        for beta, looping_is_better in ((.01, False), (2., True)):
            phi = potential(env)
            loop = shaping_reward(1,beta,beta,phi[neighbor],phi[neighbor],False,env.d_max)
            finish = 1 + shaping_reward(1,beta,beta,phi[neighbor],0.,True,env.d_max)
            self.assertEqual(loop / (1 - GAMMA) > finish, looping_is_better)


if __name__ == "__main__":
    unittest.main()
