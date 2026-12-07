"""Planner configuration, compilation and Python bindings for the C++17 backup loop."""
import ctypes as ct
from dataclasses import dataclass
from functools import cache
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
METHODS = ("q_learning", "dyna_q", "dyna_q_plus", "ps", "adaptive",
           "adaptive_plus", "empirical_ps", "ps_plus", "uniform_gated", "fixed_rank")
FIELDS = ("goals", "plans", "mismatch_mass", "freeze_plans", "freeze_mismatch_mass",
          "candidate_draws", "truncations", "model_pairs", "count_entries",
          "prediction_misses", "prediction_trials", "backup_outcome_terms")


@dataclass(frozen=True)
class Planner:
    method: str
    n: int
    theta: float = .001
    conf_min: float = .75
    kappa: float = .001
    alpha: float = .2
    gamma: float = .95
    ema: float = .25
    bonus_cap: float = .05

    def native(self):
        if self.method not in METHODS or self.n < 0 or (self.method == "q_learning" and self.n):
            raise ValueError("Invalid method or planning cap")
        return Config(METHODS.index(self.method), self.n, self.theta, self.conf_min,
                      self.kappa, self.alpha, self.gamma, self.ema, self.bonus_cap)


class Config(ct.Structure):
    _fields_ = [("method", ct.c_int), ("n", ct.c_int)] + [
        (k, ct.c_double) for k in ("theta", "conf_min", "kappa", "alpha", "gamma", "ema", "bonus_cap")]


def compiler_path():
    compiler = os.environ.get("CXX") or shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        raise RuntimeError("Install a C++17 compiler (g++ or clang++) or set CXX.")
    return compiler


@cache
def library():
    source = ROOT / "src/kernel.cpp"
    build = ROOT / ".build"
    build.mkdir(exist_ok=True)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()[:16]
    suffix = ".dll" if os.name == "nt" else ".dylib" if sys.platform == "darwin" else ".so"
    target = build / ("planner-" + digest + suffix)
    if not target.exists():
        compiler = compiler_path()
        temp = target.with_name(f"{target.stem}-{os.getpid()}{suffix}")
        flags = ["-static-libgcc", "-static-libstdc++"] if os.name == "nt" else ["-fPIC"]
        subprocess.run([compiler, "-std=c++17", "-O3", "-shared", *flags, str(source),
                        "-o", str(temp)], check=True)
        temp.replace(target)
    if os.name == "nt" and shutil.which("g++"):
        # MinGW's optional threading runtime lives alongside g++.
        compiler_dir = os.add_dll_directory(str(Path(shutil.which("g++")).parent))
    lib = ct.CDLL(str(target))
    I, D, P = ct.c_int, ct.c_double, ct.c_void_p
    lib.make_agent.argtypes = [Config, I, ct.c_uint32]
    lib.make_agent.restype = P
    lib.free_agent.argtypes = [P]
    lib.learn.argtypes = [P, I, I, I, P, D]
    lib.inspect_agent.argtypes = [P, I, I]
    lib.inspect_agent.restype = D
    lib.train.argtypes = [Config, ct.c_uint32, P, P, I, I, I, I, I, I, D, I, P, P, P]
    for func in (lib.free_agent, lib.learn, lib.train):
        func.restype = None
    return lib


def simulate(env, planner, seed, budget, lag=0, stride=25):
    if budget % stride or env.change_step and env.change_step % stride:
        raise ValueError("Budget and phase boundary must align with checkpoints")
    behavior, planning = np.random.SeedSequence(seed).spawn(2)
    noise = np.random.default_rng(behavior).random((budget, 3))
    trace = np.empty((budget // stride, len(FIELDS)), dtype=np.float64)
    policies = np.empty((len(trace), env.n_states), dtype=np.uint8)
    events = np.empty(2, dtype=np.int32)
    library().train(planner.native(), int(planning.generate_state(1)[0]), env.moves.ctypes.data,
                    noise.ctypes.data, env.start_state, env.goal_state, env.cap, budget,
                    env.change_step or budget+1, lag, env.slip, stride, trace.ctypes.data,
                    policies.ctypes.data, events.ctypes.data)
    return trace, policies, events

