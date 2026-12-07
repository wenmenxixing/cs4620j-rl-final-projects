"""Generate all publication figures directly from completed experiments and grid tables."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
import numpy as np

from .experiments import BUDGET, CONFS, LAGS, SLIPS, STRIDE, THETAS, case, environment
from .reporting import LABEL, interval, label, wilson

COLORS = dict(q_learning="#444B56", dyna_q="#0072B2", dyna_q_plus="#B56A00",
              ps="#873E73", adaptive="#008060", adaptive_plus="#C94920", empirical_ps="#5B52A3")
MARKERS = dict(q_learning="x", dyna_q="o", dyna_q_plus="v", ps="s", adaptive="D",
               adaptive_plus="^", empirical_ps="P")
INK="#233242"
GRID="#DFE4E8"


def style():
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"axes.titlesize":11,
                         "axes.titleweight":"bold","axes.labelcolor":INK,"text.color":INK,
                         "axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#9AA4AE",
                         "axes.grid":True,"axes.axisbelow":True,"grid.color":GRID,"grid.linewidth":.65,
                         "legend.frameon":False,"pdf.fonttype":42,"ps.fonttype":42,
                         "axes.titlelocation":"left","savefig.facecolor":"white"})


def save(fig, directory, name):
    for ext in ("pdf","png"):
        fig.savefig(directory/f"{name}.{ext}",dpi=300,bbox_inches="tight",pad_inches=.15)
    plt.close(fig)


def title(ax,letter,text):
    ax.set_title(f"{letter}   {text}",loc="left",pad=10)


def bounds(stat, scale=1):
    return np.array([stat[k] for k in ("mean","lo","hi")],dtype=float)/scale


def band(ax,x,y,lo,hi,color,ls="-",marker=None):
    ax.fill_between(x,lo,hi,color=color,alpha=.10,lw=0)
    ax.plot(x,y,color=color,lw=1.65,ls=ls,marker=marker,markersize=4)


def time_curve(ax,directory,c,opt=False,plan_axis=False):
    with np.load(directory/"runs"/(c.key+".npz")) as file:
        curves=file["curves"]
    color=COLORS[c.planner.method]
    ls="--" if c.planner.n==5 else "-"
    x=np.arange(1,curves.shape[1]+1)*STRIDE
    values=curves[:,:,2 if opt else 0]
    if plan_axis:
        # Parametric curve at matched real checkpoints. Show horizontal
        # uncertainty at each thousandth real interaction for variable work.
        x,xlo,xhi=interval(curves[:,:,1]/1000)
        if c.planner.method not in ("q_learning","dyna_q","dyna_q_plus"):
            ix=np.arange(1000//STRIDE-1,len(x),1000//STRIDE)
            ax.hlines(values.mean(axis=0)[ix],xlo[ix],xhi[ix],colors=color,lw=1)
    if opt:
        stats=np.array([wilson(col) for col in values.T]).T
    else:
        stats=interval(values)
    band(ax,x,*stats,color,ls)


def handles(methods, pooled=False):
    out=[]
    for m in methods:
        txt="PS / Adaptive" if pooled and m=="ps" else LABEL[m]
        out.append(Line2D([],[],color=COLORS[m],marker=MARKERS[m],label=txt,lw=1.7,ms=5))
    return out


def legend(fig,artists,columns=None):
    fig.legend(handles=artists,loc="outside lower center",ncols=columns or len(artists),
               columnspacing=1.35,handlelength=1.8,fontsize=9)


def fig_env(out):
    fig,axes=plt.subplots(2,3,figsize=(11.4,5.8),layout="constrained")
    configs=[("static",0,"Static"),("blocking",0,"Blocking · before"),("blocking",1,"Blocking · after"),
             ("slip",0,"Stochastic slip"),("shortcut",0,"Shortcut · before"),("shortcut",1,"Shortcut · after")]
    for letter,ax,(name,phase,head) in zip("ABCDEF",axes.flat,configs):
        env=environment(name,.2 if name=="slip" else 0.)
        path=env.shortest_path(phase)
        for r in range(env.rows):
            for c in range(env.cols):
                ax.add_patch(Rectangle((c-.5,r-.5),1,1,facecolor="#4D5969" if (r,c) in env.walls[phase]
                                       else "#F8F9F8",edgecolor="white",linewidth=1.1))
        ys,xs=zip(*(divmod(s,env.cols) for s in path))
        ax.plot(xs,ys,color=COLORS["dyna_q"],linewidth=2)
        for s,text,fc in [(env.start_state,"S",INK),(env.goal_state,"G",COLORS["adaptive"])]:
            r,c=divmod(s,env.cols)
            ax.scatter(c,r,s=180,color=fc,zorder=5)
            ax.text(c,r,text,ha="center",va="center",weight="bold",color="white",fontsize=8,zorder=6)
        ax.set(xlim=(-.5,8.5),ylim=(5.5,-.5),aspect="equal")
        ax.axis("off")
        title(ax,letter,f"{head}   ·   {len(path)-1} steps")
    fig.suptitle("Maze geometry and shortest intended-action routes",fontsize=15,weight="bold")
    save(fig,out,"fig0_topic5_environments")


def fig_static(directory,out,summary):
    fig,axes=plt.subplots(2,2,figsize=(11.4,7.5),layout="constrained")
    (a,b),(d,e)=axes
    methods=["q_learning","dyna_q","dyna_q_plus","ps","adaptive_plus"]
    configs=[case("static","q_learning")]+[case("static",m,n) for m in methods[1:] for n in (5,50)]
    for c in configs:
        m=c.planner.method
        time_curve(a,directory,c)
        time_curve(b,directory,c,plan_axis=True)
        if c.planner.n!=5:
            time_curve(d,directory,c,opt=True)
        row=summary["cases"][c.key]
        x,xl,xh=bounds(row["plans"],1000)
        y,yl,yh=bounds(row["goals"])
        e.errorbar(x,y,xerr=[[x-xl],[xh-x]],yerr=[[y-yl],[yh-y]],fmt=MARKERS[m],
                   color=COLORS[m],mfc="white" if c.planner.n==5 else COLORS[m],ms=6,
                   elinewidth=1,capsize=2,zorder=3)
    pts=sorted(set((summary["cases"][k]["plans"]["mean"]/1000,summary["cases"][k]["goals"]["mean"])
                   for k in summary["static_frontier_at_equal_real_budget"]))
    e.step(*zip(*pts),where="post",color="#7C8791",lw=1.1,ls=":",zorder=1)
    title(a,"A","Learning from real interactions")
    title(b,"B","Goals against cumulative simulated work")
    title(d,"C","Shortest-route attainment · cap 50 and Q-learning")
    title(e,"D","Final performance and planning cost")
    for ax in (a,b,e): ax.set_ylabel("Original goals")
    a.set_xlabel("Real interactions")
    d.set(xlabel="Real interactions",ylabel="Fraction of seeds",ylim=(-.04,1.06))
    for ax in (b,e):
        ax.set_xscale("symlog",linthresh=1)
        ax.set_xticks([0,1,5,20,100,200],["0","1","5","20","100","200"])
        ax.set_xlabel("Planning updates (thousands)")
    fig.suptitle("Static maze   |   Real experience and simulated work",fontsize=15,weight="bold")
    guide=handles(methods,True)+[Line2D([],[],ls="--",color=INK,label="Cap 5"),
                                  Line2D([],[],ls="-",color=INK,label="Cap 50")]
    legend(fig,guide)
    save(fig,out,"fig1_static_budget_frontier")


def fig_change(directory,out,stats):
    fig,axes=plt.subplots(2,3,figsize=(15,7.5),layout="constrained",
                          gridspec_kw={"width_ratios":[1.25,1.2,.85]})
    methods=["q_learning","dyna_q","dyna_q_plus","ps","adaptive","adaptive_plus"]
    for row,env in enumerate(("blocking","shortcut")):
        a,b,d=axes[row]
        letters="ABC" if row==0 else "DEF"
        title(a,letters[0],env.capitalize()+" maze")
        title(b,letters[1],"Latency · counts show discoveries / recoveries")
        title(d,letters[2],"Post-change planning")
        change=environment(env,0.).change_step
        a.axvline(change,color="#717B83",lw=1,ls=":")
        names=[]
        for j,m in enumerate(methods):
            c=case(env,m)
            time_curve(a,directory,c)
            s=stats[c.key]
            names.append(f"{LABEL[m]}   {s['discovery']['n']}/{s['stability']['n']}")
            for key,offset,col in [("discovery",-.18,"#0072B2"),("stability",.18,"#D38322")]:
                if not s[key]["n"]: continue
                y,lo,hi=bounds(s[key])
                b.barh(j+offset,y,height=.27,color=col,alpha=.8)
                b.errorbar(y,j+offset,xerr=[[max(0,y-lo)],[max(0,hi-y)]],fmt="none",
                           ecolor=INK,elinewidth=1,capsize=2)
            v,lo,hi=bounds(s["post_plans"],1000)
            d.barh(j,v,height=.54,color=COLORS[m],alpha=.83)
            d.errorbar(v,j,xerr=[[max(0,v-lo)],[max(0,hi-v)]],fmt="none",ecolor=INK,capsize=2)
        a.set(xlabel="Real interactions",ylabel="Cumulative original goals")
        b.set(xlabel="Real interactions among attaining seeds",yticks=range(len(names)),yticklabels=names)
        b.invert_yaxis()
        d.set(xlabel="Planning updates (thousands)",yticks=range(len(names)),yticklabels=[LABEL[m] for m in methods])
        d.invert_yaxis()
    fig.suptitle("Barrier changes   |   Discovery, stabilization and planning cost",fontsize=15,weight="bold")
    guides=handles(methods)+[Line2D([],[],lw=6,color="#0072B2",label="Stage 1"),
                             Line2D([],[],lw=6,color="#D38322",label="Stage 2")]
    legend(fig,guides)
    save(fig,out,"fig2_two_stage_recovery")


def sweep(ax,x,cases,key,stats,scale=1):
    seq=np.stack([bounds(stats[c.key][key],scale) for c in cases]).T
    m=cases[0].planner.method
    band(ax,x,*seq,COLORS[m],"--" if cases[0].planner.n==5 else "-",MARKERS[m])


def fig_stress(out,stats):
    fig,axes=plt.subplots(2,3,figsize=(13,7.1),layout="constrained")
    methods=[("q_learning",0),("dyna_q",5),("dyna_q",50),("ps",50),("adaptive",50),("empirical_ps",50)]
    for m,n in methods:
        cases=[case("slip",m,n,slip=p) for p in SLIPS]
        for ax,key in zip(axes[0],("goals","final_return","mismatch_fraction")):
            if key=="mismatch_fraction" and m in ("q_learning","empirical_ps"): continue
            sweep(ax,SLIPS,cases,key,stats)
        if m=="empirical_ps": continue
        cases=[case("blocking",m,n,lag=l) for l in LAGS]
        for ax,key in zip(axes[1],("post_goals","freeze_mismatch_mass","freeze_plans")):
            sweep(ax,LAGS,cases,key,stats,1000 if key.startswith("freeze") else 1)
    for ax,letter,head,unit in zip(axes.flat,"ABCDEF",
            ("Goals under slip","Frozen greedy policy","Single-sample backup error",
             "Goals after barrier shift","Wrong backups during freeze","All backups during freeze"),
            ("Original goals","Expected discounted goal reward","Expected mismatch fraction",
             "Post-change goals","Mismatched backups (thousands)","Planning updates (thousands)")):
        title(ax,letter,head)
        ax.set_ylabel(unit)
    for ax in axes[0]:
        ax.set(xticks=SLIPS,xlabel="Slip probability")
    for ax in axes[1]:
        ax.set(xticks=LAGS,xlabel="Model freeze (real interactions)")
    fig.suptitle("Model errors   |   Stochastic transitions and delayed refresh",fontsize=15,weight="bold")
    guides=[Line2D([],[],ls="--" if n==5 else "-",marker=MARKERS[m],color=COLORS[m],
                   label=label(case("slip",m,n))) for m,n in methods]
    legend(fig,guides)
    save(fig,out,"fig3_stale_and_stochastic")


def heat(ax,cells,stats,key,scale,xticks,yticks):
    vals=np.array([[bounds(stats[c.key][key],scale) for c in row] for row in cells])
    cmap=LinearSegmentedColormap.from_list("teal",["#F1F5F5","#B5D6CE","#53988E","#145954"])
    norm=Normalize(0,vals[:,:,0].max() or 1)
    ax.grid(False)
    nr,nc=vals.shape[:2]
    ax.pcolormesh(np.arange(nc+1)-.5,np.arange(nr+1)-.5,vals[:,:,0],
                  cmap=cmap,norm=norm,shading="flat")
    ax.set(xlim=(-.5,nc-.5),ylim=(nr-.5,-.5))
    for i,row in enumerate(vals):
        for j,(v,lo,hi) in enumerate(row):
            col="white" if norm(v)>.72 else INK
            ax.text(j,i-.11,f"{v:.1f}",ha="center",va="center",color=col,weight="bold",fontsize=9)
            ax.text(j,i+.19,f"[{lo:.1f}, {hi:.1f}]",ha="center",va="center",color=col,fontsize=7)
    ax.set(xticks=range(len(xticks)),xticklabels=xticks,yticks=range(len(yticks)),yticklabels=yticks)
    ax.tick_params(length=0)
    for spine in ax.spines.values(): spine.set_visible(False)


def fig_ablation(out,stats):
    fig,axes=plt.subplots(2,2,figsize=(11.8,8.1),layout="constrained",height_ratios=(1.55,1))
    envs=list(BUDGET)
    methods=("dyna_q","fixed_rank","ps","uniform_gated","adaptive","ps_plus","adaptive_plus")
    cells=[[case(e,m,slip=.2 if e=="slip" else 0.) for e in envs] for m in methods]
    sens=[[case("slip","adaptive",slip=.2,theta=t,conf_min=c) for c in CONFS] for t in THETAS]
    for j,(metric,scale) in enumerate((("goals",1),("plans",1000))):
        ax=axes[0,j]
        heat(ax,cells,stats,metric,scale,["Static","Blocking","Shortcut","Slip 0.2"],[LABEL[m] for m in methods])
        title(ax,"AB"[j],["Component ablations · original goals","Component ablations · planning updates (k)"][j])
        ax=axes[1,j]
        heat(ax,sens,stats,metric,scale,[f"{c:g}" for c in CONFS],[f"{t:g}" for t in THETAS])
        title(ax,"CD"[j],["Slip 0.2 · original goals","Slip 0.2 · planning updates (k)"][j])
        ax.set(xlabel="Minimum model confidence",ylabel="Priority threshold")
    fig.suptitle("Planner components and sensitivity   |   Mean and 95% intervals",fontsize=15,weight="bold")
    save(fig,out,"fig4_ablations_and_sensitivity")


def plot_all(directory,out):
    directory,out=Path(directory),Path(out)
    out.mkdir(exist_ok=True,parents=True)
    style()
    summary=json.loads((directory/"summary.json").read_text())
    fig_env(out)
    fig_static(directory,out,summary)
    fig_change(directory,out,summary["cases"])
    fig_stress(out,summary["cases"])
    fig_ablation(out,summary["cases"])

