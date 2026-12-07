"""Single CPU reproduction entry point. Run from any working directory."""
import argparse
import json
from pathlib import Path
import platform
import time

import numpy as np

from src.experiments import run

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", action="store_true", help="seeds 0..4, isolated pilot output")
    parser.add_argument("--seeds", type=int, default=30)
    parser.add_argument("--jobs", type=int, default=1, help="independent maze workers (default 1)")
    parser.add_argument("--plot-only", action="store_true")
    args = parser.parse_args()
    seeds = 5 if args.pilot else args.seeds
    if min(seeds, args.jobs) < 1:
        parser.error("seeds and jobs must be positive")
    out = ROOT / ("pilot" if args.pilot else "")
    results = out / "results"
    started = time.perf_counter()
    if not args.plot_only:
        run(results / "raw", seeds, args.pilot, args.jobs)
        training_seconds = time.perf_counter() - started
        from src.reporting import summarize
        summarize(results)
    from src.plotting import plot_all
    plot_all(results, out / "figures")
    if not args.plot_only:
        import matplotlib
        record = dict(seeds=list(range(seeds)), jobs=args.jobs, python=platform.python_version(),
                      numpy=np.__version__, matplotlib=matplotlib.__version__,
                      training_seconds=training_seconds, total_seconds=time.perf_counter()-started)
        (results / "execution.json").write_text(json.dumps(record, indent=2), encoding="utf8")
    print(f"Completed in {time.perf_counter()-started:.1f} s", flush=True)


if __name__ == "__main__":
    main()
