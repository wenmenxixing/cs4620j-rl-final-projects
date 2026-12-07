"""Single entry point for the disjoint pilot, confirmatory runs, and figure rebuild."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
import unittest

os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import matplotlib
import numpy as np

from src.experiments import run_suite
from src.planners import ROOT, compiler_path
from src.reporting import summarize


def verify_outputs(directory, manifest, figures=None):
    from PIL import Image
    from src.experiments import STRIDE
    checked = 0
    for key, config in manifest["cases"].items():
        rows = json.loads((directory/"runs"/(key+".json")).read_text())
        assert [r["seed"] for r in rows] == manifest["seeds"]
        with np.load(directory/"runs"/(key+".npz")) as file:
            curves = file["curves"]
        budget = manifest["budgets"][config["env"]]
        assert curves.shape == (len(rows),budget//STRIDE,3)
        assert (np.diff(curves[:,:,:2],axis=1)>=0).all()
        for curve,r in zip(curves,rows):
            assert tuple(curve[-1,:2]) == (r["goals"],r["plans"])
            assert 0 <= r["plans"] <= config["planner"]["n"]*budget
            assert r["pre_plans"]+r["post_plans"] == r["plans"]
            assert r["pre_goals"]+r["post_goals"] == r["goals"]
            assert r["backup_outcome_terms"] >= r["plans"]
            checked += 1
    images = {}
    if figures:
        for png in sorted(figures.glob("fig*.png")):
            with Image.open(png) as img:
                assert all(abs(v-300)<.1 for v in img.info["dpi"])
                images[png.name] = dict(pixels=list(img.size),dpi=list(img.info["dpi"]),
                                        sha256=hashlib.sha256(png.read_bytes()).hexdigest())
                img.verify()
            pdf = png.with_suffix(".pdf").read_bytes()
            assert pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-100:]
        assert len(images) == 5
    return dict(seed_runs_checked=checked,checkpoint_fields=["goals","plans","intended_shortest"],
                figure_pngs=images)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--pilot",action="store_true",help="5 independent seeds 1000–1004")
    mode.add_argument("--plot-only",action="store_true",help="rebuild figures from saved full runs")
    parser.add_argument("--seeds",type=int,default=30)
    parser.add_argument("--workers",type=int)
    args=parser.parse_args()
    if args.seeds<=0 or args.workers is not None and args.workers<=0:
        parser.error("seeds and workers must be positive")
    base=ROOT/"results"
    if args.plot_only:
        from src.plotting import plot_all
        summarize(base)
        plot_all(base,ROOT/"figures")
        return
    directory=base/"pilot" if args.pilot else base
    seeds=list(range(1000,1005)) if args.pilot else list(range(args.seeds))
    if not args.pilot and args.seeds!=30:
        directory=base/f"seeds_{args.seeds}"
    start=time.perf_counter()
    suite=unittest.defaultTestLoader.discover(str(ROOT/"tests"))
    tests=unittest.TextTestRunner(verbosity=1).run(suite)
    if not tests.wasSuccessful():
        raise SystemExit(1)
    test_time=time.perf_counter()-start
    manifest=run_suite(directory,seeds,args.workers)
    mark=time.perf_counter()
    summarize(directory)
    summary_time=time.perf_counter()-mark
    figure_time=0
    figure_path=None
    if not args.pilot:
        from src.plotting import plot_all
        mark=time.perf_counter()
        figure_path=ROOT/"figures" if len(seeds)==30 else directory/"figures"
        plot_all(directory,figure_path)
        figure_time=time.perf_counter()-mark
    verification=verify_outputs(directory,manifest,figure_path)
    files=[*sorted((ROOT/"src").glob("*.py")),ROOT/"src/kernel.cpp",ROOT/"run_all.py",
           ROOT/"tests/test_sanity.py",ROOT/"requirements.txt"]
    execution=dict(finished_utc=datetime.now(timezone.utc).isoformat(),python=sys.version,
                   executable=sys.executable,platform=platform.platform(),numpy=np.__version__,
                   matplotlib=matplotlib.__version__,compiler=subprocess.check_output(
                       [compiler_path(),"--version"],text=True).splitlines()[0],
                   seeds=seeds,configurations=len(manifest["cases"]),workers=manifest["workers"],
                   tests_passed=tests.testsRun,test_seconds=test_time,
                   training_and_evaluation_seconds=manifest["training_and_evaluation_seconds"],
                   summary_seconds=summary_time,figure_seconds=figure_time,
                   elapsed_seconds=time.perf_counter()-start,verification=verification,
                   source_sha256={str(f.relative_to(ROOT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files})
    (directory/"execution.json").write_text(json.dumps(execution,indent=2),encoding="utf8")
    print(f"Completed {len(seeds)} seeds in {execution['elapsed_seconds']:.1f} s. Results in {directory}.")


if __name__=="__main__":
    main()

