"""Figures 0–4 from the archived seed data. No training or seed selection here."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, LogNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
import numpy as np

from .agents import ALGOS, CHECKPOINT
from .envs import DEPTHS, make_env
from .experiments import BETAS, BUDGET, ETAS, LINK_METHODS, MAZES, TAUS, read_maze
from .reporting import describe, resamples, select
from .shaping import METHODS

LABEL = dict(zip(METHODS, ("Sparse", "Dense", "Fixed", "Blind decay", "Naive decay", "Strict adaptive")))
COLOR = dict(zip(METHODS, ("#343943", "#D55E00", "#0072B2", "#AC7710", "#AD598E", "#00846C")))
MARK = dict(zip(METHODS, ("o", "v", "s", "D", "P", "^")))
SHORT = ("Sp", "De", "Fx", "Bl", "Nv", "St")
ALABEL = ("Q-learning", "SARSA", "Expected SARSA")
MAPS = {"d0":"Aligned (d = 0)", "d8":"Deep detour (d = 8)", "blocking":"Blocking maze",
        "shortcut":"Shortcut maze"}
WALL = "#5A636B"


def save(fig, directory, name, note=None):
    if note:
        fig.supxlabel(note,fontsize=8,color="#454D54",weight="normal")
    fig.savefig(directory / (name + ".pdf"), bbox_inches="tight", pad_inches=.09)
    fig.savefig(directory / (name + ".png"), dpi=300, bbox_inches="tight", pad_inches=.09)
    plt.close(fig)


def legend(ax, methods=METHODS, extra=()):
    ax.axis("off")
    handles = [Line2D([], [], color=COLOR[m], marker=MARK[m], label=LABEL[m], lw=1.6) for m in methods]
    ax.legend(handles=handles + list(extra), loc="center", ncol=len(handles)+len(extra),
              frameon=False, columnspacing=1.3, handlelength=1.6)


def board(ax, env, phase, mark_trap=True):
    walls = np.array([list(row) for row in env.layouts[phase]]) == "#"
    ax.imshow(walls, cmap=ListedColormap(["#F8F8F5", WALL]), vmin=0, vmax=1, interpolation="nearest")
    if mark_trap:
        for s in env.trap_states:
            r,c = divmod(s,env.cols)
            ax.add_patch(Rectangle((c-.46,r-.46),.92,.92,fill=False,ec="#C34B16",lw=1.15,zorder=4))
    ax.set(xticks=[], yticks=[], xlim=(-.5,env.cols-.5), ylim=(env.rows-.5,-.5))
    for spine in ax.spines.values():
        spine.set_visible(False)


def endpoints(ax, env):
    for state, label in ((env.start,"S"),(env.goal,"G")):
        r,c = divmod(state,env.cols)
        ax.text(c,r,label,ha="center",va="center",weight="bold",color="#101820",fontsize=8,
                bbox=dict(boxstyle="round,pad=.06", fc="white", ec="none", alpha=.9),zorder=6)


def route(ax, path, cols, **kw):
    x = np.asarray(path)
    offset = kw.pop("offset", 0)
    ax.plot(x % cols + offset, x // cols + offset, **kw)


def layouts(directory):
    fig = plt.figure(figsize=(10.5,5.0), layout="constrained")
    outer = fig.add_gridspec(2,1,height_ratios=[1,.85])
    for row, names in enumerate((MAZES[:5], ("blocking","blocking","shortcut","shortcut"))):
        inner = outer[row].subgridspec(1,len(names))
        for j,name in enumerate(names):
            ax = fig.add_subplot(inner[j])
            env = make_env(name)
            phase = j % 2 if row else 0
            path = env.shortest_path(phase)
            board(ax,env,phase,mark_trap=not row)
            route(ax,path,env.cols,color="#0072B2",lw=1.8)
            endpoints(ax,env)
            title = (f"{name.capitalize()} · {('before','after')[phase]}" if row else f"d = {DEPTHS[j]}")
            ax.set_title(f"{title}   ($L^*$ = {len(path)-1})")
    fig.suptitle("Maze geometry and shortest paths\n"
                 "Blue traces show BFS solutions. Orange outlines mark the two-cell static pocket.",fontsize=12)
    save(fig,directory,"fig0_maze_layouts")


def interval_line(ax,x,stats,m):
    mean = [v["mean"] for v in stats]
    lo,hi = np.array([v["ci95"] for v in stats]).T
    ax.fill_between(x,lo,hi,color=COLOR[m],alpha=.12,linewidth=0)
    ax.plot(x,mean,color=COLOR[m],marker=MARK[m],lw=1.4,ms=3.8,label=LABEL[m])


def static(report,directory):
    fig = plt.figure(figsize=(12.6,7.1),layout="constrained")
    gs = fig.add_gridspec(4,len(BETAS),height_ratios=[1,1,.85,.17])
    for j,b in enumerate(BETAS):
        for row,key in enumerate(("threshold_restricted","goals","delta")):
            ax = fig.add_subplot(gs[row,j])
            if key == "delta":
                ax.axhline(0.,color="#686868",lw=.8,ls="--")
                interval_line(ax,DEPTHS,report["boundary"][str(b)],"fixed_pbrs")
                ax.set(xlabel="Detour depth",ylim=(-330,145))
            else:
                for method in METHODS:
                    series = []
                    for maze in MAZES[:5]:
                        groups = report["mazes"][maze]["groups"]
                        series.append(groups[select(groups,method,b)]["metrics"][key])
                    interval_line(ax,DEPTHS,series,method)
                ax.set_ylim((-350,10400) if row==0 else (-15,465))
            ax.set_xticks(DEPTHS)
            if row==0:
                ax.set_title(f"β = {b:g}",weight="bold")
            if j==0:
                ax.set_ylabel(("Restricted steps\nto stable policy","Original goals\nper 10,000 steps",
                               "Goal difference\nfixed − sparse")[row])
    legend(fig.add_subplot(gs[3,:]))
    fig.suptitle("Static detours at equal optimal path length",fontsize=14,weight="bold")
    n = len(report["seed_ids"])
    save(fig,directory,"fig1_static_detour_boundary",
         f"Means and pointwise 95% seed-bootstrap bands (n = {n}). Unreached thresholds are capped at 10,000 interactions.")


def curve_ci(arr):
    n = len(arr)
    means = arr[resamples(n)].mean(axis=1)
    return arr.mean(axis=0), *np.quantile(means,[.025,.975],axis=0)


def error_point(ax,x,stat,color,marker="o",size=5):
    y = stat["mean"]
    lo, hi = stat["ci95"]
    ax.vlines(x,lo,hi,color=color,lw=1.4)
    ax.plot(x,y,marker=marker,ms=size,color=color,ls="none")


def changing(report,raw,directory):
    fig = plt.figure(figsize=(11.3,6.1),layout="constrained")
    gs = fig.add_gridspec(3,3,height_ratios=[1,1,.18],width_ratios=[1.65,1,1])
    for row,maze in enumerate(MAZES[-2:]):
        cs,a = raw[maze]
        ax, first, stable = [fig.add_subplot(gs[row,k]) for k in range(3)]
        ax.axvline(make_env(maze).change_step,color="#545B61",ls="--",lw=1)
        for j,m in enumerate(METHODS):
            i = select(cs,m)
            y,lo,hi = curve_ci(a["curve_goals"][i])
            x = CHECKPOINT*np.arange(1,len(y)+1)
            ax.plot(np.r_[0,x],np.r_[0,y],color=COLOR[m],lw=1.6)
            ax.fill_between(x,lo,hi,color=COLOR[m],alpha=.13,lw=0)
            stats = report["mazes"][maze]["groups"][i]["metrics"]
            for panel,key in ((first,"first_gate"),(stable,"stable_gate")):
                stat = stats[key+"_restricted"]
                panel.bar(j,stat["mean"],color=COLOR[m],width=.67,alpha=.72)
                error_point(panel,j,stat,COLOR[m],size=2.5)
        for panel in (first,stable):
            panel.set(xticks=range(6), xticklabels=SHORT, ylim=(0,4200))
        ax.set(xlabel="Training interactions",ylabel="Cumulative original goals",title=MAPS[maze])
        first.set(title="First training goal via new gate",ylabel="Restricted post-change steps")
        stable.set(title="Stable greedy route via new gate")
    legend(fig.add_subplot(gs[2,:]))
    fig.suptitle("Adaptation after a barrier change  ·  β = 1",fontsize=14,weight="bold")
    save(fig,directory,"fig2_changing_mazes",
         f"Means and pointwise 95% seed-bootstrap intervals (n = {len(report['seed_ids'])}). Unreached recovery events are capped at 4,000 steps.")


def greedy_trace(env,policy,phase):
    trace = [env.start]
    seen = set()
    while trace[-1] != env.goal and trace[-1] not in seen:
        s = trace[-1]
        seen.add(s)
        trace.append(int(env.transitions[phase,s,policy[s]]))
    return trace


def mechanisms(report,raw,directory):
    fig = plt.figure(figsize=(11.0,6.7),layout="constrained")
    gs = fig.add_gridspec(3,4,height_ratios=[1,1,.22],width_ratios=[1.2,1.2,1,.95])
    for row,maze in enumerate(("d8","blocking")):
        cs,a = raw[maze]
        env = make_env(maze)
        phase = int(maze=="blocking")
        for col,m in enumerate(("fixed_pbrs","adaptive_dyn_pbrs")):
            ax = fig.add_subplot(gs[row,col])
            i = select(cs,m)
            board(ax,env,phase)
            visits = a["visits"][phase,i].sum(axis=0).astype(float)
            share = (100*visits/visits.sum()).reshape(env.rows,env.cols)
            ax.imshow(np.ma.masked_where(share==0,share),cmap="YlGnBu",norm=LogNorm(.01,100),
                      interpolation="nearest")
            tr = a["seed0_training"][i]
            route(ax,tr[tr>=0],env.cols,color="#BC5090",lw=1.15,offset=-.13,zorder=4)
            g = greedy_trace(env,a["seed0_greedy_policy"][i],phase)
            route(ax,g,env.cols,color="#202020",lw=1.1,ls="--",offset=.12,zorder=5)
            if g[-1]!=env.goal:
                rr,cc = divmod(g[-1],env.cols)
                ax.plot(cc+.15,rr+.15,"x",ms=7,mew=1.6,color="#202020",zorder=7)
            endpoints(ax,env)
            ax.set_title(f"{'d = 8' if row==0 else 'Post-block'} · {LABEL[m]}")
        groups = report["mazes"][maze]["groups"]
        for col,key in enumerate((("trap_visits" if row==0 else "post_trap"),"residual_max"),2):
            ax = fig.add_subplot(gs[row,col])
            for x,m in enumerate(("adaptive_dyn_pbrs","naive_decay_pbrs","blind_decay_pbrs")):
                stat = groups[select(cs,m)]["metrics"][key]
                error_point(ax,x,stat,COLOR[m],MARK[m],7)
            ax.set(xticks=range(3),xticklabels=["Strict","Naive","Blind"],xlim=(-.45,2.45))
            if col==3:
                ax.set_yscale("log")
                ax.set_title("Full-run peak residual |R|")
            else:
                ax.set_title("Pocket visits" if row==0 else "Post-block trap visits")
    bar = fig.add_subplot(gs[2,:2])
    bar.axis("off")
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=LogNorm(.01,100),cmap="YlGnBu"),
                      cax=bar.inset_axes([.08,.55,.84,.32]),orientation="horizontal")
    cb.set_label("Share of training arrivals (%)",fontsize=8)
    ax = fig.add_subplot(gs[2,2:])
    ax.axis("off")
    ax.text(.5,.5,"Seed 0: pink = last complete training episode\nDashed = final greedy path; × = repeated state",
            ha="center",va="center",fontsize=8.5)
    fig.suptitle("Trap occupancy, example paths and telescoping diagnostics  ·  β = 1",
                 fontsize=13,weight="bold")
    save(fig,directory,"fig3_mechanisms_and_heatmaps",
         f"Occupancy pools all {len(report['seed_ids'])} seeds. Points show seed means and 95% bootstrap intervals.")


def stress(report,directory):
    fig = plt.figure(figsize=(11.7,10.0),layout="constrained")
    gs = fig.add_gridspec(5,3,height_ratios=[1.2,.94,.94,.9,.14])
    for j,maze in enumerate(("d0","d8","blocking")):
        groups = report["mazes"][maze]["groups"]
        ax = fig.add_subplot(gs[0,j])
        for k,m in enumerate(LINK_METHODS):
            for x,algo in enumerate(ALGOS):
                stat = groups[select(groups,m,algo=algo)]["metrics"]["goals"]
                error_point(ax,x+(k-1.5)*.13,stat,COLOR[m],MARK[m])
        ax.set(xticks=range(3),xticklabels=("Q","SARSA","Exp. SARSA"),xlim=(-.5,2.5),
               title=MAPS[maze],ylabel="Original goals (β = 1)" if j==0 else "")
        # Report a within-maze difference so the three environments share a scale.
        for row,b in enumerate((.5,1.),1):
            ax = fig.add_subplot(gs[row,j])
            base = groups[select(groups,"sparse")]["metrics"]["goals"]["mean"]
            data = np.array([[groups[select(groups,"adaptive_dyn_pbrs",b,tau=t,eta=e)]
                              ["metrics"]["goals"]["mean"]-base for t in TAUS] for e in ETAS])
            scale = max(1, max(abs(x) for x in stress_values(report,b)))
            ax.imshow(data,cmap="RdBu",vmin=-scale,vmax=scale,aspect="auto")
            for r,c in np.ndindex(data.shape):
                value = data[r,c]
                value_label = f"{value:+.1f}" if abs(value)<1 else f"{value:+.0f}"
                ax.text(c,r,value_label,ha="center",va="center",
                        color="white" if abs(data[r,c])>.6*scale else "#17232A",fontsize=9)
            ax.set(xticks=range(3),xticklabels=TAUS,yticks=range(3),yticklabels=ETAS,
                   xlabel="Stagnation window τ",ylabel=f"β = {b:g}    decay η" if j==0 else "",
                   title="Strict minus sparse goals" if row==1 else "")
    groups = report["mazes"]["shortcut"]["groups"]
    for j,(key,title) in enumerate((("post_goals","Shortcut · post-change goals"),
                                    ("stable_gate_attainment","Shortcut · stable new-route fraction"),
                                    ("beta_at_change","Shortcut · weight when gate opens"))):
        ax = fig.add_subplot(gs[3,j])
        for k,recover in enumerate((False,True)):
            stat = groups[select(groups,"adaptive_dyn_pbrs",recover=recover)]["metrics"][key]
            error_point(ax,k,stat,("#555C62","#00846C")[k],size=7)
        ax.set(xticks=[0,1],xticklabels=["Irreversible","Gentle recovery"],xlim=(-.45,1.45),title=title)
        if j:
            ax.set_ylim(-.04,1.04)
    legend(fig.add_subplot(gs[4,:]),LINK_METHODS)
    fig.suptitle("TD control, stagnation-window sensitivity and shortcut recovery",fontsize=14,weight="bold")
    save(fig,directory,"fig4_algo_and_stress_tests",
         f"Seed means (n = {len(report['seed_ids'])}). Whiskers show 95% bootstrap intervals for means and Wilson intervals for attainment.")


def stress_values(report,beta):
    for maze in ("d0","d8","blocking"):
        groups = report["mazes"][maze]["groups"]
        base = groups[select(groups,"sparse")]["metrics"]["goals"]["mean"]
        for c in groups:
            if "E4_sensitivity" in c["suites"] and c["beta"]==beta:
                yield c["metrics"]["goals"]["mean"]-base


def plot_all(results,directory):
    directory.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"axes.titlesize":9.7,
                         "axes.labelsize":9,"axes.spines.top":False,"axes.spines.right":False,
                         "axes.grid":False,"pdf.fonttype":42,"axes.titlepad":6})
    report = json.loads((results/"summary.json").read_text(encoding="utf8"))
    raw = {name:read_maze(results/"raw",name) for name in ("d8","blocking","shortcut")}
    layouts(directory)
    static(report,directory)
    changing(report,raw,directory)
    mechanisms(report,raw,directory)
    stress(report,directory)
