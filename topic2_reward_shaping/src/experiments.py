"""Factorial design and reusable per-maze raw archives for E1–E4."""
from concurrent.futures import ProcessPoolExecutor
from functools import partial
import json
from pathlib import Path

import numpy as np

from .agents import ALGOS, train
from .envs import DEPTHS, make_env
from .shaping import METHODS

BETAS = (0.25, 0.5, 0.75, 1., 2.)
TAUS = (25, 250, 1000)
ETAS = (0.25, 0.5, 0.9)
LINK_METHODS = ("sparse", "naive_dense", "fixed_pbrs", "adaptive_dyn_pbrs")
MAZES = tuple(f"d{d}" for d in DEPTHS) + ("blocking", "shortcut")
BUDGET = {name: (5000 if name == "blocking" else 7000 if name == "shortcut" else 10000)
          for name in MAZES}


def design(maze, pilot=False):
    configs = []
    def add(suite, method, beta=1., algo="q_learning", tau=250, eta=0.5, recover=False):
        values = dict(method=method, beta=beta, algo=algo, tau=tau, eta=eta, recover=recover)
        for config in configs:
            if all(config[k] == v for k, v in values.items()):
                config["suites"].append(suite)
                return
        configs.append(dict(**values, suites=[suite]))
    if maze.startswith("d"):
        for beta in BETAS:
            for method in METHODS:
                add("E1", method, beta)
    else:
        for method in METHODS:
            add("E2", method)
    if maze in ("d8", "blocking"):
        for method in METHODS:
            add("E3_mechanism", method)
    if maze in ("d0", "d8", "blocking"):
        for algo in ALGOS:
            for method in LINK_METHODS:
                add("E3_algorithm", method, algo=algo)
        for beta in (.5, 1.):
            for tau in TAUS:
                for eta in ETAS:
                    add("E4_sensitivity", "adaptive_dyn_pbrs", beta=beta, tau=tau, eta=eta)
    if maze == "shortcut":
        for recover in (False, True):
            add("E4_recovery", "adaptive_dyn_pbrs", recover=recover)
    if pilot and maze in ("d0", "d8"):
        add("pilot_dense_scale", "naive_dense", beta=0.01)
    return configs


def run_maze(maze, *, directory, seeds, pilot):
    configs = design(maze, pilot)
    arrays = train(make_env(maze), configs, seeds, BUDGET[maze])
    np.savez_compressed(directory / f"{maze}.npz", **arrays)
    (directory / f"{maze}.json").write_text(json.dumps(configs, indent=2), encoding="utf8")
    return f"{maze}: {len(configs)} arms x {seeds} seeds x {BUDGET[maze]} steps"


def run(directory: Path, seeds, pilot, jobs):
    directory.mkdir(parents=True, exist_ok=True)
    worker = partial(run_maze, directory=directory, seeds=seeds, pilot=pilot)
    if jobs == 1:
        for maze in MAZES:
            print(worker(maze), flush=True)
        return
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for line in pool.map(worker, MAZES):
            print(line, flush=True)


def read_maze(directory, maze):
    configs = json.loads((directory / f"{maze}.json").read_text(encoding="utf8"))
    with np.load(directory / f"{maze}.npz", allow_pickle=False) as archive:
        return configs, {key: archive[key] for key in archive}
