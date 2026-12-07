"""Seed-level uncertainty and reproducible tables; no pooling of individual steps."""
from functools import cache
import json
from math import sqrt
from pathlib import Path

import numpy as np

from .experiments import BUDGET, CONFS, SLIPS, THETAS, case, design

RESAMPLES, BOOT_SEED = 2000, 46205
BINARY = {"final_optimal", "final_intended_shortest", "discovery_attained", "stability_attained"}
LABEL = dict(q_learning="Q-learning", dyna_q="Dyna-Q", dyna_q_plus="Dyna-Q+",
             ps="PS", adaptive="Adaptive", adaptive_plus="Adaptive+", empirical_ps="Count PS",
             ps_plus="PS + bonus", uniform_gated="Uniform gated", fixed_rank="Fixed rank")


def label(c):
    m,n = c.planner.method,c.planner.n
    return LABEL[m] + (f" ({n})" if n else "")


@cache
def bootstrap_indices(n):
    return np.random.default_rng(BOOT_SEED).integers(n, size=(RESAMPLES,n))


def interval(values):
    a = np.asarray(values,dtype=float)
    if not len(a):
        return [None,None,None]
    means = a[bootstrap_indices(len(a))].mean(axis=1)
    return [a.mean(axis=0), *np.quantile(means,[.025,.975],axis=0)]


def wilson(values):
    n=len(values)
    if not n:
        return [None,None,None]
    z=1.959963984540054
    p=sum(values)/n
    denom=1+z*z/n
    center=(p+z*z/(2*n))/denom
    half=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/denom
    return [p,max(0.,center-half),min(1.,center+half)]


def pack(vals,binary=False):
    vals=[v for v in vals if v is not None]
    mean,lo,hi=(wilson if binary else interval)(vals)
    return dict(n=len(vals),mean=mean,lo=lo,hi=hi)


def fmt(stat, digits=2):
    if stat["mean"] is None:
        return "—"
    return ("{mean:,.%df} [{lo:,.%df}, {hi:,.%df}]" % (digits,digits,digits)).format(**stat)


def load_data(directory):
    directory=Path(directory)
    man=json.loads((directory/"manifest.json").read_text())
    rows={k:json.loads((directory/"runs"/(k+".json")).read_text()) for k in man["cases"]}
    return man,rows


def contrasts():
    tests=[]
    def add(name,a,b,metrics):
        tests.extend((name,a,b,metric) for metric in metrics)
    a,b=case("static","adaptive"),case("static","dyna_q")
    add("Static adaptive − Dyna-Q50",a,b,("goals","plans"))
    add("Static Dyna-Q50 − Dyna-Q5",b,case("static","dyna_q",5),("goals","plans"))
    for env in ("static","blocking","shortcut"):
        add(env+" Adaptive+ − Adaptive", case(env,"adaptive_plus"),case(env,"adaptive"),
            ("goals","plans","final_optimal") if env=="static" else
            ("post_goals","post_plans","discovery_restricted","recovery_restricted","stability_attained"))
    for p in SLIPS:
        methods=[("dyna_q",50,"dyna_q",5),("adaptive",50,"ps",50),
                 ("empirical_ps",50,"adaptive",50),("adaptive",50,"dyna_q",5)]
        for m,n,m2,n2 in methods:
            a,b=case("slip",m,n,slip=p),case("slip",m2,n2,slip=p)
            add(f"Slip {p:g} {label(a)} − {label(b)}",a,b,
                ("goals","plans","final_success","final_return","mismatch_fraction"))
    for lag in (0,100,300,600):
        a,b=case("blocking","adaptive",lag=lag),case("blocking","ps",lag=lag)
        add(f"Lag {lag} Adaptive − PS",a,b,("post_goals","post_plans","freeze_mismatch_mass","freeze_plans"))
        if lag:
            for m in ("adaptive","ps","dyna_q"):
                add(f"{LABEL[m]} lag {lag} − immediate",case("blocking",m,lag=lag),
                    case("blocking",m),("post_goals","post_plans"))
    for env in BUDGET:
        p=.2 if env=="slip" else 0.
        for m,m2 in (("adaptive_plus","ps_plus"),("adaptive","uniform_gated"),("ps","fixed_rank")):
            add(f"{env} {LABEL[m]} − {LABEL[m2]}",case(env,m,slip=p),case(env,m2,slip=p),
                ("goals","plans"))
    for t,c in ((.05,0.),(.001,.95),(1.,.75)):
        add(f"Sensitivity θ={t:g}, c={c:g} − default",
            case("slip","adaptive",slip=.2,theta=t,conf_min=c),case("slip","adaptive",slip=.2),
            ("goals","plans"))
    return tests


def summarize(directory):
    directory=Path(directory)
    manifest,rows=load_data(directory)
    groups=design()
    stats={k:{m:pack([r[m] for r in data],m in BINARY) for m in data[0] if m!="seed"}
           for k,data in rows.items()}
    comparisons={}
    for name,a,b,m in contrasts():
        ra,rb=rows[a.key],rows[b.key]
        assert [r["seed"] for r in ra]==[r["seed"] for r in rb]==manifest["seeds"]
        dif=[x[m]-y[m] for x,y in zip(ra,rb) if x[m] is not None and y[m] is not None]
        comparisons.setdefault(name,{})[m]=pack(dif)
    frontier=[]
    for c in groups["E1"]:
        x,y=stats[c.key]["plans"]["mean"],stats[c.key]["goals"]["mean"]
        if not any(stats[d.key]["plans"]["mean"]<=x and stats[d.key]["goals"]["mean"]>=y
                   and (stats[d.key]["plans"]["mean"]<x or stats[d.key]["goals"]["mean"]>y)
                   for d in groups["E1"]):
            frontier.append(c.key)
    summary=dict(seeds=manifest["seeds"],bootstrap_seed=BOOT_SEED,resamples=RESAMPLES,
                 cases=stats,paired=comparisons,static_frontier_at_equal_real_budget=frontier)
    (directory/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False),encoding="utf8")
    text=["# Topic 5 results", "", f"Paired seeds {manifest['seeds'][0]}–{manifest['seeds'][-1]}. "
          "Entries give seed means and pointwise 95% percentile bootstrap intervals (2,000 draws). "
          "Attainment proportions use Wilson intervals. Pairwise differences use paired seed resampling. "
          "Intervals are unadjusted for multiplicity. A dash indicates an undefined estimand.", ""]
    sections=[
        ("E1","Static efficiency",["goals","plans","goals_per_1000_plans","final_optimal"]),
        ("E2","Stage outcomes",["pre_goals","post_goals","pre_plans","post_plans"]),
        ("E2","Discovery and stabilization",["discovery_attained","discovery","stability_attained","stability","recovery_restricted"]),
        ("E3_slip","Stochastic dynamics",["goals","final_success","final_return","plans","mismatch_fraction"]),
        ("E3_slip","Model size and work",["model_pairs","count_entries","candidate_draws","backup_outcome_terms","prediction_miss_rate"]),
        ("E3_lag","Stale model",["post_goals","post_plans","freeze_plans","freeze_mismatch_mass","freeze_fraction"]),
        ("E4_components","Components",["goals","plans","candidate_draws","final_optimal"]),
        ("E4_sensitivity","Sensitivity at slip 0.2",["goals","plans","final_success","mismatch_fraction"])]
    for g,title,metrics in sections:
        text.extend([f"## {title}","","| Condition | "+" | ".join(m.replace("_"," ") for m in metrics)+" |",
                     "|---|"+"---:|"*len(metrics)])
        for c in groups[g]:
            cond=f"{c.env}, {label(c)}"
            if g=="E3_slip": cond+=f", p={c.slip:g}"
            if g=="E3_lag": cond+=f", lag={c.lag}"
            if g=="E4_sensitivity": cond+=f", θ={c.planner.theta:g}, c={c.planner.conf_min:g}"
            cells=[fmt(stats[c.key][m],3 if "fraction" in m or "return" in m or "success" in m else 2)
                   for m in metrics]
            text.append("| "+cond+" | "+" | ".join(cells)+" |")
        text.append("")
    text.extend(["Stage times are means among seeds attaining the indicated event. "
                 "Restricted recovery counts 3,000 steps for a seed without confirmation. "
                 "At-risk denominators for all conditional means are in summary.json.", "",
                 "## Paired differences","","| Contrast | Metric | Difference [95% CI] |",
                 "|---|---|---:|"])
    for name,metrics in comparisons.items():
        for m,stat in metrics.items():
            text.append(f"| {name} | {m.replace('_',' ')} | {fmt(stat,3)} |")
    text.extend(["","## Static mean Pareto frontier","",
                 ", ".join(label(c) for c in groups["E1"] if c.key in frontier)+
                 " at 4,000 real steps. Coincident methods share frontier membership."])
    (directory/"summary_tables.md").write_text("\n".join(text)+"\n",encoding="utf8")
    return summary

