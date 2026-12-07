import unittest

import numpy as np

from src.envs import BlockingMaze, ShortcutMaze, StaticMaze, StochasticMaze
from src.experiments import final_evaluation, run_one, case
from src.planners import Planner, library, simulate


class MazeTests(unittest.TestCase):
    def test_bfs(self):
        for env, lengths in [(StaticMaze(), (16,16)), (BlockingMaze(), (10,16)),
                             (ShortcutMaze(), (16,10)), (StochasticMaze(.3), (16,16))]:
            self.assertEqual(tuple(len(env.shortest_path(i))-1 for i in (0,1)), lengths)

    def test_global_clock_and_cap(self):
        env = BlockingMaze(change_step=1, cap=1)
        env.s = 4*9+8
        self.assertEqual(env.step(0)[:4], (35,0.,False,True))
        env.reset()
        env.s = 4*9+8
        self.assertEqual(env.step(0)[:4], (44,0.,False,True))
        env.reset()
        env.s = 7
        self.assertEqual(env.step(1)[:4], (8,1.,True,False))
        self.assertEqual(env.total_steps,3)

    def test_evaluation(self):
        env = StaticMaze()
        policy = np.zeros(54,dtype=int)
        path = env.shortest_path()
        for s,z in zip(path,path[1:]):
            policy[s] = np.where(env.moves[0,s]==z)[0][0]
        success, ret = final_evaluation(env,policy,.95)
        self.assertEqual(success,1)
        self.assertAlmostEqual(ret,.95**15)
        self.assertEqual(final_evaluation(env,np.zeros(54,dtype=int),.95), (0.,0.))


class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.env = StaticMaze()
        self.lib = library()
        self.agents = []

    def agent(self, name, n, **kw):
        p = self.lib.make_agent(Planner(name,n,**kw).native(),8,42)
        self.agents.append(p)
        return p

    def tearDown(self):
        for p in self.agents:
            self.lib.free_agent(p)

    def learn(self,p,k,z,freeze=0):
        self.lib.learn(p,k,z,freeze,self.env.moves.ctypes.data,0.)

    def test_counters_and_empty_queue(self):
        for method,n in [("q_learning",0),("dyna_q",5),("dyna_q_plus",50),("ps",50)]:
            p = self.agent(method,n)
            for _ in range(17):
                self.learn(p,4,1)
            self.assertEqual(self.lib.inspect_agent(p,4,2),0 if method=="ps" else 17*n)

    def test_bonus_is_simulation_only(self):
        for n in [0,50]:
            p=self.agent("dyna_q_plus",n)
            for _ in range(20):
                self.learn(p,4,1)
            values=[self.lib.inspect_agent(p,k,0) for k in range(4,8)]
            self.assertEqual(max(values)>0,n>0)
        self.assertEqual(self.env.step(0)[1],0.)

    def test_confidence_and_freeze(self):
        p=self.agent("adaptive",0)
        for _ in range(10):
            self.learn(p,4,1)
        self.assertEqual(self.lib.inspect_agent(p,4,1),1.)
        self.learn(p,4,2,1)
        self.assertEqual(self.lib.inspect_agent(p,4,3),1)
        self.assertEqual(self.lib.inspect_agent(p,4,1),.75)
        self.learn(p,4,2)
        self.assertEqual(self.lib.inspect_agent(p,4,1),.5625)
        self.assertEqual(self.lib.inspect_agent(p,4,3),2)
        self.learn(p,4,2)
        self.assertAlmostEqual(self.lib.inspect_agent(p,4,1),.671875)

    def test_slip_ema(self):
        e=StochasticMaze(.3)
        e.reset(seed=123)
        p=self.agent("adaptive",0)
        conf=[]
        for _ in range(150):
            e.s=12
            z,*_=e.step(1)
            self.learn(p,49,z)
            conf.append(self.lib.inspect_agent(p,49,1))
        self.assertLess(np.mean(conf),.85)
        self.assertGreater(np.std(conf),.05)

    def test_terminal_bootstrap_and_truncation(self):
        p=self.agent("q_learning",0)
        self.learn(p,4,8)
        self.assertAlmostEqual(self.lib.inspect_agent(p,4,0),.2)
        self.learn(p,0,1)  # time limit at nonterminal 1 must still bootstrap
        self.assertAlmostEqual(self.lib.inspect_agent(p,0,0),.2*.95*.2)

    def test_predecessor_replacement_and_empirical_support(self):
        for name in ("ps","adaptive","empirical_ps"):
            p=self.agent(name,0)
            self.learn(p,4,2)
            self.learn(p,4,3)
            self.assertEqual(self.lib.inspect_agent(p,8,6),int(name=="empirical_ps"))
            self.assertEqual(self.lib.inspect_agent(p,12,6),1)
            if name=="empirical_ps":
                self.assertEqual(self.lib.inspect_agent(p,4,9),2)

    def test_oracle_mismatch_is_fractional_under_slip(self):
        p=self.agent("dyna_q",5)
        k=4*12+1
        self.lib.learn(p,k,13,0,self.env.moves.ctypes.data,.2)
        self.assertAlmostEqual(self.lib.inspect_agent(p,k,8),1.)
        self.assertEqual(self.lib.inspect_agent(p,k,7),5)

    def test_gate_removes_contradicted_priority(self):
        p=self.agent("adaptive",0)
        self.learn(p,4,8)
        self.assertGreater(self.lib.inspect_agent(p,4,4),0.)
        self.learn(p,4,1,1)
        self.learn(p,4,1,1)
        self.assertEqual(self.lib.inspect_agent(p,4,4),0.)
        self.assertEqual(self.lib.inspect_agent(p,4,3),8)

    def test_stationary_equivalence_and_seed_replay(self):
        args=(StaticMaze(),Planner("ps",50),17,2000)
        a=simulate(*args)
        for other in (simulate(*args), simulate(args[0],Planner("adaptive",50),*args[2:])):
            for x,y in zip(a,other):
                np.testing.assert_array_equal(x,y)

    def test_stage_censoring_and_fixed_budget(self):
        r,_=run_one(case("blocking","dyna_q",5),1000)
        self.assertEqual(r["pre_plans"],5000)
        self.assertEqual(r["post_plans"],15000)
        if r["stability"] is None:
            self.assertEqual(r["recovery_restricted"],3000)
        else:
            self.assertGreaterEqual(r["stability"],50)

