"""Build the CS4620J talk, or run its package and layout checks with --audit-only.

Requires python-pptx and Pillow. Run from any directory. The default reference
is the sibling course's blank SJTU template. Use --template PATH after moving it.
Only the generic layout artwork and theme are imported from that file.
"""

import argparse
import hashlib
import json
import re
from copy import deepcopy
from io import BytesIO
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

from PIL import Image
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Inches, Pt


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REFERENCE = PROJECT.parents[1] / "ME467" / "final project" / "ME4670J Final Project Presentation Template.pptx"
OUT = HERE / "CS4620J_Final_Project_Slides.pptx"
COURSE = "CS4620J: Reinforcement Learning · Fall 2026"
TITLE = ("When Helpful Priors Turn Misleading: Finite-Budget Failure Boundaries and "
         "Adaptive Dynamic Safeguards for Potential-Based Reward Shaping")
RED, GREEN, NAVY = "C8161E", "175943", "1E3A5F"
WHITE, INK, MUTED, BORDER, PALE = "FFFFFF", "1E293B", "5B6B7C", "D8E2DC", "EDF6F1"
I = Inches
CENTER, LEFT, RIGHT = PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.RIGHT
FIGURES = ["fig0_maze_layouts", "fig1_static_detour_boundary", "fig2_changing_mazes",
           "fig3_mechanisms_and_heatmaps", "fig4_algo_and_stress_tests"]


def clean_presentation(template):
    """Use a fresh package with two SJTU layouts and no source presentation slides."""
    donor, deck = Presentation(template), Presentation()
    deck.slide_width, deck.slide_height = donor.slide_width, donor.slide_height
    master = deck.slide_masters[0]
    master.part.part_related_by(RT.THEME)._blob = donor.slide_masters[0].part.part_related_by(RT.THEME).blob
    for shape in list(master.shapes):
        shape._element.getparent().remove(shape._element)
    for layout in list(deck.slide_layouts)[2:]:
        deck.slide_layouts.remove(layout)
    for index, name in enumerate(["SJTU Cover", "SJTU Content"]):
        layout = deck.slide_layouts[index]
        src = donor.slides[index].slide_layout
        layout.name = name
        for shape in list(layout.shapes):
            shape._element.getparent().remove(shape._element)
        for shape in src.shapes:
            if shape.is_placeholder:
                continue
            xml = deepcopy(shape._element)
            # Copy only the image parts referenced by this decorative object.
            for blip in xml.xpath(".//a:blip[@r:embed]"):
                old = blip.get(qn("r:embed"))
                _, new = layout.part.get_or_add_image_part(BytesIO(src.part.related_part(old).blob))
                blip.set(qn("r:embed"), new)
            layout.shapes._spTree.append(xml)
            target = layout.shapes[-1]
            if target.left < 0 and target.shape_type == MSO_SHAPE_TYPE.PICTURE:
                # The cover illustration originally bled equally past both edges.
                left, original = target.left, target.width
                target.crop_left = -left / original
                target.crop_right = (original + left - deck.slide_width) / original
                target.left, target.width = 0, deck.slide_width
    props = deck.core_properties
    props.title, props.subject, props.author = TITLE, COURSE, "CS4620J project team"
    props.last_modified_by, props.comments = "CS4620J project team", ""
    props.keywords = "reinforcement learning, reward shaping, tabular TD control"
    return deck


def color(code):
    return RGBColor.from_string(code)


def box(slide, x, y, w, h, fill=WHITE, edge=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(x), I(y), I(w), I(h))
    shape.name = "Decoration"
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    if edge:
        shape.line.color.rgb, shape.line.width = color(edge), Pt(.8)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def format_text(frame, value, size, tint, bold, align, font="Arial"):
    """Write editable text. _{...} and ^{...} denote native baseline shifts."""
    frame.clear()
    frame.word_wrap, frame.auto_size = True, MSO_AUTO_SIZE.NONE
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    for index, line in enumerate(value.split("\n")):
        p = frame.add_paragraph() if index else frame.paragraphs[0]
        p.alignment = align
        p.space_before = p.space_after = Pt(0)
        for token in re.split(r"([_^]\{[^}]+\})", line):
            if not token:
                continue
            r = p.add_run()
            shifted = token.startswith(("_{", "^{"))
            r.text = token[2:-1] if shifted else token
            r.font.name, r.font.size, r.font.bold = font, Pt(size), bold
            r.font.color.rgb = color(tint)
            if shifted:
                r._r.get_or_add_rPr().set("baseline", "-25000" if token[0] == "_" else "30000")
    return frame


def txt(s, x, y, w, h, value, size=16, tint=INK, bold=False, align=LEFT, font="Arial"):
    sh = s.shapes.add_textbox(I(x), I(y), I(w), I(h))
    sh.name = "Text | " + value.split("\n")[0][:60]
    format_text(sh.text_frame, value, size, tint, bold, align, font)
    return sh


def card(s, x, y, w, h, title, body, accent=GREEN, size=16, fill=WHITE):
    box(s, x, y, w, h, fill, BORDER)
    box(s, x, y, .055, h, accent)
    txt(s, x+.21, y+.09, w-.40, .39, title, 15.8, accent, True)
    txt(s, x+.21, y+.53, w-.40, h-.64, body, size)


def band(s, y, label, message, label_width=2.1, size=15.6):
    box(s, .55, y, 12.23, .68, PALE, BORDER)
    box(s, .55, y, .06, .68, GREEN)
    txt(s, .78, y+.04, label_width, .60, label, 15, GREEN, True)
    txt(s, .9+label_width, y+.04, 11.66-label_width, .60, message, size)


def figure(s, index, x, y, w, h):
    path = PROJECT / "figures" / (FIGURES[index]+".png")
    with Image.open(path) as im:
        ratio = im.width/im.height
    # Fit a frame around the source aspect ratio without cropping or stretching.
    iw = min(w-.12, (h-.12)*ratio)
    ih = iw/ratio
    bx, by = x+(w-iw)/2, y+(h-ih)/2
    box(s, bx-.055, by-.055, iw+.11, ih+.11, WHITE, BORDER)
    sh = s.shapes.add_picture(str(path), I(bx), I(by), width=I(iw), height=I(ih))
    sh.name = "Figure | "+FIGURES[index]


def table(s, x, y, widths, heights, rows, size=15, aligns=None):
    """Editable PowerPoint table using the reference's green header and banding."""
    t = s.shapes.add_table(len(rows), len(widths), I(x), I(y), I(sum(widths)), I(sum(heights)))
    t.name = "Table | "+rows[0][0]
    tbl = t.table
    for j,w in enumerate(widths):
        tbl.columns[j].width = I(w)
    for i,row in enumerate(rows):
        tbl.rows[i].height = I(heights[i])
        for j,value in enumerate(row):
            cell = tbl.cell(i,j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = color(GREEN if i==0 else (WHITE if i%2 else PALE))
            cell.margin_top = cell.margin_bottom = 0
            cell.margin_left = cell.margin_right = I(.08)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            format_text(cell.text_frame, value, size, WHITE if i==0 else INK, i==0,
                        aligns[j] if aligns else (LEFT if j==0 else CENTER))
    return t


def content(deck, title, active, notes):
    slide = deck.slides.add_slide(deck.slide_layouts[1])
    txt(slide, 1.18, .035, 6.19, .65, title, 24, WHITE, True)
    items = [("Background",.97), ("Problem",.70), ("Method",.64), ("Results",.65), ("Conclusion",.91)]
    x = 7.57
    for i,(label,w) in enumerate(items):
        if i:
            txt(slide, x, .21, .09, .30, "·", 10.5, "F4C7C7", align=CENTER)
            x += .09
        if label == active:
            box(slide, x, .21, w, .30, "A81019")
        txt(slide, x, .21, w, .30, label, 10.5, WHITE if label==active else "F4C7C7",
            label==active, CENTER)
        x += w
    txt(slide, .55, 7.07, 8.7, .25, COURSE, 10.5, MUTED)
    txt(slide, 11.68, 7.07, 1.05, .25, f"{len(deck.slides)} / 13", 10.5, MUTED, align=RIGHT)
    slide.notes_slide.notes_text_frame.text = notes
    return slide


class Results:
    def __init__(self):
        self.data = json.loads((PROJECT/"results"/"summary.json").read_text(encoding="utf-8"))
        self.execution = json.loads((PROJECT/"results"/"execution.json").read_text(encoding="utf-8"))
        assert self.data["seed_ids"] == self.execution["seeds"] == list(range(30))

    def arm(self, maze, method, **overrides):
        match = dict(method=method, beta=1, tau=250, eta=.5, algo="q_learning", recover=False)
        match.update(overrides)
        arms = self.data["mazes"][maze]["groups"]
        found = [(i,g) for i,g in enumerate(arms) if all(g[k]==v for k,v in match.items())]
        if len(found)!=1:
            raise ValueError(f"Ambiguous or missing arm: {maze}, {match}")
        return found[0]

    def mean(self, maze, method, metric="goals", **kw):
        return self.arm(maze, method, **kw)[1]["metrics"][metric]["mean"]

    def paired(self, maze, arm, ref):
        return next(p["metrics"] for p in self.data["mazes"][maze]["paired"]
                    if p["arm"]==arm and p["reference"]==ref)


FIX, STRICT, NAIVE, SPARSE = "fixed_pbrs", "adaptive_dyn_pbrs", "naive_decay_pbrs", "sparse"


def build(template):
    deck, r = clean_presentation(template), Results()
    s = deck.slides.add_slide(deck.slide_layouts[0])
    txt(s, .4, 1.94, 12.53, .60, "When Helpful Priors Turn Misleading:", 36, RED, True, CENTER)
    txt(s, .4, 2.54, 12.53, 1.08, "Finite-Budget Failure Boundaries and Adaptive Dynamic\nSafeguards for Potential-Based Reward Shaping", 29, RED, True, CENTER)
    txt(s, .55, 3.94, 12.23, .38, "CS4620J Final Project · Fall 2026", 19, GREEN, align=CENTER)
    txt(s, .55, 4.66, 12.23, .50, "[Member 1], [Member 2], [Member 3]", 23, "44546A", True, CENTER)
    txt(s, .55, 5.28, 12.23, .44, COURSE, 18, "44546A", align=CENTER)
    s.notes_slide.notes_text_frame.text = "Member 1 · 0:00–0:35. Open with a goal behind a wall. Ask what happens when the best first move increases distance. Define the outcome as goals earned while learning."

    s = content(deck, "1  Motivation", "Background",
                "Member 1 · 0:35–1:30. Ng, Harada & Russell (1999) preserve optimal policies for potential differences with the correct boundary handling. TD updates and the trajectory sampled during a finite budget can still change. L3 supplies the TD targets and L4 the changing-maze question.")
    txt(s,.59,1.02,12.10,.63,"What if the shortest route starts by moving away from the goal?",24,INK,True)
    card(s,.55,1.90,6.00,2.67,"Sparse task reward","Reaching the goal pays +1. All other moves pay 0. Until the first success, a useful detour and a wall collision give the same reward.",NAVY,17)
    card(s,6.76,1.90,6.02,2.67,"Potential-based reward shaping (PBRS)","Distance gives a signal on each step.\nΦ(s) = −D(s, G) / d_{max}.\nFixed PBRS preserves optimal policies (Ng et al., 1999). Learning speed can still change.",GREEN,16)
    card(s,.55,4.85,12.23,1.55,"CS4620J · L3 TD control and L4 changing mazes","A collision uses one interaction. After a gate moves, the learner also carries its old action values into the new layout.",RED,17)

    s = content(deck, "2  Research question and hypotheses", "Problem",
                "Member 1 · 1:30–2:25. H1 asks for a sign change at fixed weight. H2 compares strict attenuation against fixed shaping. H3 compares reversible and irreversible attenuation. These three predictions match the proposal. Evaluate original goals and gate events on paired seeds.")
    txt(s,.59,.97,12.12,.83,"When does distance guidance cost goals, and when can a learner safely weaken or restore it?",24,INK,True)
    cards=[("H1   Detour depth","With weight fixed, increasing depth will turn a goal advantage over sparse learning into a loss.",NAVY),
           ("H2   Stagnation","At high weight, decay will earn more static goals than fixed PBRS and improve new-gate discovery after blocking.",RED),
           ("H3   Recovery","Restoring weight after success will increase post-change goals and stable shortcut use over irreversible decay.",GREEN)]
    for i,(t,b,c) in enumerate(cards):
        card(s,.55+4.12*i,2.12,3.99,2.78,t,b,c,17)
    band(s,5.57,"Evaluation","Original sparse reward only. Each comparison pairs the same 30 training seeds.")

    s = content(deck, "2  Experimental testbeds", "Problem",
                "Member 1 · 2:25–3:30. Follow the blue shortest route in the depth-eight layout. The orange pocket is a two-cell blind branch. Point to the two switching layouts below. Hand the first wall collision to Member 2.")
    figure(s,0,.55,1.18,8.0,4.98)
    card(s,8.73,1.07,4.05,1.73,"Static detours","L* = 20 steps, 23 walkable cells. Initial detour d ∈ {0, 2, 4, 6, 8}. Budget: 10,000 steps.",NAVY,15.2)
    card(s,8.73,2.98,4.05,1.50,"NB4 · BlockingMaze","The gate moves after 1,000 steps. Total budget: 5,000 steps.",RED,15.2)
    card(s,8.73,4.66,4.05,1.71,"NB4 · ShortcutMaze","A shortcut opens after 3,000 steps. The old route still works. Total budget: 7,000 steps.",GREEN,15.2)

    s = content(deck, "3  Why shaping can fail", "Method",
                "Member 2 · 3:30–4:40. Derive the fresh self-loop TD error at common action value Q₀. Its Q increment is α times the displayed error. β > Q₀ is necessary and sufficient at D = dmax only. For dense shaping, the adjacent wall gives 0.095 per collision and immediate completion gives 1.10.")
    card(s,.55,1.10,6.00,1.75,"Fixed PBRS · a fresh wall action","A collision keeps distance D unchanged. With common initial action value Q₀, its TD error is",RED,17)
    card(s,6.76,1.10,6.02,1.75,"Naive dense shaping · a different incentive","Beside the goal on the deep detour, the agent can repeatedly collect a proximity bonus by pushing into the wall.",NAVY,17)
    box(s,.55,3.04,6.00,1.03,"F8F4F3",BORDER)
    txt(s,.67,3.10,5.76,.88,"δ = (1 − γ)(β D / d_{max} − Q_{0})",24,RED,True,CENTER)
    box(s,6.76,3.04,6.02,1.03,PALE,BORDER)
    txt(s,6.88,3.10,5.78,.88,"1.90  >  1.10",29,GREEN,True,CENTER)
    card(s,.55,4.31,6.00,1.86,"When the update is positive","The wall action gains value if βD/dₘₐₓ > Q₀. At maximum distance this reduces to β > Q₀.",RED,17)
    card(s,6.76,4.31,6.02,1.86,"Discounted return at β = 2","Staying at the wall earns 0.095 / (1 − 0.95) = 1.90. Entering the goal immediately earns 1.10.",GREEN,17)

    s = content(deck, "3  Stagnation-triggered dynamic PBRS", "Method",
                "Member 2 · 4:40–5:50. Strict shaping uses the next weight in the successor term (Devlin & Kudenko, 2012). The discounted sum leaves −β₀Φ(s₀) + γᵀβ_TΦ(s_T). The goal potential is zero and truncation retains its endpoint. Naive decay adds γ(βₜ − βₜ₊₁)Φ(sₜ₊₁) locally. The schedule depends on history, while Q indexes the physical state.")
    box(s,.55,1.03,12.23,1.56,PALE,BORDER)
    txt(s,.76,1.12,11.81,.30,"Strict dynamic potential difference",15.8,GREEN,True,CENTER)
    txt(s,.76,1.52,11.81,.77,"F_{t} = γ β_{t+1} Φ(s_{t+1}) − β_{t} Φ(s_{t})",30,GREEN,True,CENTER)
    card(s,.55,2.84,6.00,2.02,"After τ goal-free steps","Multiply β by η. Default: τ = 250 and η = 0.5. A goal clears the counter. A timeout preserves it.",NAVY,17)
    card(s,6.76,2.84,6.02,2.02,"When guidance may help again","Optional gentle recovery restores 5% of the gap to the initial weight after each goal.",GREEN,17)
    card(s,.55,5.02,12.23,1.37,"Why the successor weight matters","Consecutive terms cancel, leaving only the endpoints. Naive-Decay uses the old weight twice and leaves a residual when β changes.",RED,16)

    gain=r.data["boundary"]["0.5"]
    s = content(deck, "4  E1 · Static failure boundary", "Results",
                "Member 2 · 5:50–6:55. Read the fixed-minus-sparse row by weight. H1's sign change across depths did not occur. The reversal lies between the tested weights 0.5 and 0.75. At d=8 and β=1, compare fixed to strict. All reported goals are original-task goals.")
    figure(s,1,.55,1.05,8.35,5.34)
    card(s,9.07,1.05,3.71,1.58,"Weight flips the sign","Fixed PBRS beats sparse at β = 0.5 and trails it at 0.75 at every tested depth.",RED,15)
    card(s,9.07,2.80,3.71,1.72,"Depth narrows the gain",f"At β = 0.5, fixed adds {gain[0]['mean']:+.2f} goals at d = 0 and {gain[-1]['mean']:+.2f} at d = 8. H1’s crossover never occurs.",NAVY,15)
    card(s,9.07,4.69,3.71,1.70,"High-weight rescue",f"At d = 8 and β = 1:\nFixed PBRS   {r.mean('d8',FIX):.2f} goals\nStrict Adaptive   {r.mean('d8',STRICT):.2f} goals",GREEN,15)

    s = content(deck, "4  E2 · When the layout changes", "Results",
                "Member 2 · 6:55–8:00. Strict discovers the replacement gate on all 30 seeds but never attains three stable optimal checks on blocking. Fixed finds the gate on two seeds. Reduced β changes subsequent updates while previously learned Q values persist. Hand off to Member 3 for mechanism diagnostics.")
    figure(s,2,.55,1.01,7.67,5.42)
    txt(s,8.41,1.03,4.37,.39,"Mean goals after the switch",15.8,GREEN,True)
    rows=[["Method","Blocking","Shortcut"]]
    rows.extend([[label]+[f"{r.mean(m,method,'post_goals'):.2f}" for m in ("blocking","shortcut")]
                 for label,method in [("Fixed",FIX),("Strict",STRICT),("Sparse",SPARSE)]])
    table(s,8.41,1.56,[1.51,1.42,1.44],[.43,.43,.43,.43],rows,14.2)
    card(s,8.41,3.48,4.37,1.53,"BlockingMaze","All 30 strict runs found the new gate. Reducing β leaves old Q-values in place.",RED,15.4)
    card(s,8.41,5.16,4.37,1.24,"ShortcutMaze","Fixed guidance earned more goals than irreversible decay.",GREEN,15.4)

    s = content(deck, "4  E3 · What drove the rescue?", "Results",
                "Member 3 · 8:00–9:05. Heatmaps aggregate 30 seeds; path overlays illustrate seed 0. The residual is the mean of seedwise maximum absolute episode errors, including partial episodes. A 250-step window matches the cap, discounting the naive defect by γ^249. The paired interval spans zero. Strict telescoping costs no extra interactions.")
    figure(s,3,.55,1.03,8.28,5.38)
    card(s,9.0,1.03,3.78,1.43,"Visits to the blind pocket",f"Fixed {r.mean('d8',FIX,'trap_visits'):,.1f}, strict {r.mean('d8',STRICT,'trap_visits'):,.1f}.\nDeep detour, β = 1.",GREEN,15.3)
    str_res=r.mean("d8",STRICT,"residual_max")
    nai_res=r.mean("d8",NAIVE,"residual_max")
    card(s,9.0,2.62,3.78,1.63,"Mean per-seed peak residual",f"Strict   {str_res/1e-16:.2f} × 10^{{−16}}\nNaive-Decay   {nai_res/1e-7:.5f} × 10^{{−7}}",NAVY,16)
    si,ni=r.arm("d8",STRICT)[0],r.arm("d8",NAIVE)[0]
    lo,hi=r.paired("d8",ni,si)["goals"]["ci95"]
    card(s,9.0,4.42,3.78,1.98,"Both decay rules rescued goals",f"Strict {r.mean('d8',STRICT):.2f}, naive {r.mean('d8',NAIVE):.2f}.\nStrict minus naive, paired\n95% CI [−{hi:.2f}, +{-lo:.2f}].",RED,15.2)

    s = content(deck, "4  E3/E4 · Stress tests", "Results",
                "Member 3 · 9:05–10:15. First compare TD targets, then the two windows at fixed β₀=η=0.5. The short window produces 8.60 cuts before the first goal versus 0.33 at the default. Finally show recovery, which operates both before and after the shortcut opens.")
    figure(s,4,.55,.93,6.49,5.61)
    tds=[r.mean("d8",STRICT,algo=a) for a in ["q_learning","sarsa","expected_sarsa"]]
    card(s,7.25,1.03,5.53,1.60,"All three TD targets retained the rescue",f"Deep-detour goals: Q-learning {tds[0]:.2f}, SARSA {tds[1]:.2f}, Expected SARSA {tds[2]:.2f}.",NAVY,15.8)
    card(s,7.25,2.80,5.53,1.62,"Early decay discards helpful guidance",f"At d = 0 and β₀ = η = 0.5, shortening τ from 250 to 25 cuts goals from {r.mean('d0',STRICT,beta=.5):.2f} to {r.mean('d0',STRICT,beta=.5,tau=25):.2f}.",RED,15.8)
    diff=r.paired("shortcut",r.arm("shortcut",STRICT,recover=True)[0],r.arm("shortcut",STRICT)[0])["post_goals"]
    rate0=r.mean("shortcut",STRICT,"stable_gate_attainment")
    rate1=r.mean("shortcut",STRICT,"stable_gate_attainment",recover=True)
    card(s,7.25,4.60,5.53,1.80,"Gentle recovery on ShortcutMaze",f"{diff['mean']:+.2f} post-change goals, with {diff['wins']}/30 paired wins. Stable shortcut use rose from {rate0:.1%} to {rate1:.1%}, supporting H3.",GREEN,15.8)

    s = content(deck, "5  Limits of the evidence", "Conclusion",
                "Member 3 · 10:15–11:10. Distinguish measured deficits from their explanation. The experiment did not reset Q at the switch or separately vary depth and starting distance. Seeds 0–4 informed the design and appear in the main sweep. These runs use tabular physical-state TD estimates.")
    entries=[
        ("Retained action values","Decay changes future rewards. Resetting Q at the switch would help measure the cost of retaining old values.",RED),
        ("Initialization","All main arms start at Q₀ = 0.5. The five-seed zero-start pilot produced much lower goal counts.",NAVY),
        ("Depth and starting distance","Holding L* = 20 fixes the relationship D(S,G) = 20 − 2d. Depth and initial potential change together.",GREEN),
        ("Exploratory seed reuse","Pilot seeds 0–4 helped choose the weight grid and also appear among seeds 0–29. Intervals are pointwise.",NAVY)]
    for i,(t,b,c) in enumerate(entries):
        card(s,.55+(i%2)*6.21,1.07+(i//2)*1.93,6.01,1.75,t,b,c,16)
    band(s,5.51,"Tabular scope","Q depends on physical state alone. Generalization to replay or learned representations remains open.",2.0,15.5)

    s = content(deck, "5  Takeaways and reproducibility", "Conclusion",
                "Member 3 · 11:10–12:00. Summarize the weight boundary, attenuation and reversible recovery. The runtime is total wall time with one CPU process, including reporting. Team roles follow the proposal and need confirmation. End here; slide 13 is for questions.")
    for i,(t,b,c) in enumerate([
        ("Weight set the boundary","Fixed PBRS gained goals at β = 0.5 and lost goals at β = 0.75 across all five depths.",RED),
        ("Attenuation freed the learner","Weakening the prior reduced pocket visits. Using the next weight preserved exact telescoping.",GREEN),
        ("Recovery helped after a shortcut","Restoring a little guidance after success increased both post-change goals and stable shortcut use.",NAVY)]):
        card(s,.55+4.12*i,1.07,3.99,2.14,t,b,c,15.5)
    box(s,.55,3.43,12.23,1.05,PALE,BORDER)
    txt(s,.75,3.49,5.80,.91,"python run_all.py --seeds 30",18,GREEN,True,font="Consolas")
    txt(s,6.63,3.49,5.92,.91,f"{r.execution['total_seconds']:.2f} s total · one CPU process\n7 mazes · 30 paired seeds · run from project root",15,INK)
    txt(s,.59,4.72,12.06,.43,"Proposed team contributions",16,GREEN,True)
    for i,(label,details) in enumerate([("Member 1","Mazes, shortest paths and terminal handling"),("Member 2","Shaping schedules, TD agents and paired runs"),("Member 3","Seed-level analysis, diagnostics and figures")]):
        x=.59+4.12*i
        txt(s,x,5.24,3.90,.31,label,15.2,NAVY,True)
        txt(s,x,5.64,3.90,.66,details,15.5)

    s = content(deck, "Q&A · Pilot and protocol", "Conclusion",
                "Backup only, outside the 12-minute talk. The pilot means use five seeds on the aligned maze at β=1. Static timeouts are 250 steps and changing-maze timeouts 400. Greedy ties are fixed by seed and state. Missing events contribute the full observation window; report attainment with restricted time. E2 post-change windows are 4,000 steps in both mazes.")
    txt(s,.58,1.00,12.10,.39,"Aligned maze pilot · β = 1 · mean goals in 10,000 steps · seeds 0–4",16,GREEN,True)
    table(s,.55,1.48,[2.24,2.73,3.68,3.58],[.41,.40,.40],
          [["Initial Q","Fixed PBRS","Strict Adaptive","Sparse"],["0.0","0.0","0.2","12.6"],["0.5","5.4","340.8","304.8"]],14.4)
    txt(s,.58,2.91,12.10,.37,"Main sweep · training and statistical protocol",16,GREEN,True)
    table(s,.55,3.36,[2.11,10.12],[.37,.42,.49,.52,.43,.47,.47],
          [["Setting","Specification"],
           ["TD control","α = 0.2, γ = 0.95, ε = 0.1, Q₀ = 0.5. Q-learning, SARSA and Expected SARSA."],
           ["Budgets / caps","Static 10,000 / 250. Blocking 5,000 / 400. Shortcut 7,000 / 400. Every collision costs one step."],
           ["Weight schedule","β ∈ {0.25, 0.5, 0.75, 1, 2}. Default (τ, η) = (250, 0.5). Recovery fraction 0 or 0.05 per goal."],
           ["Stress grid","τ ∈ {25, 250, 1,000}, η ∈ {0.25, 0.5, 0.9}, β₀ ∈ {0.5, 1}. Blind half-life: 250 steps."],
           ["Stable route","3 shortest greedy checks, 100 steps apart. Unreached events count at the full observation budget."],
           ["Inference","30 paired seeds. Pointwise 95% CIs: 2,000 whole-seed bootstrap draws, RNG 462. Wilson for rates. No multiplicity adjustment."]],12.7,[LEFT,LEFT])
    deck.save(OUT)
    print(f"Saved {OUT}")


def audit():
    deck = Presentation(OUT)
    assert len(deck.slides)==13 and len(deck.slide_layouts)==2
    found, num_shapes, pairs = [], 0, 0
    max_ratio_error = 0
    with ZipFile(OUT) as z:
        parts=[n for n in z.namelist() if n.endswith((".xml",".rels"))]
        for n in parts:
            raw=z.read(n).decode("utf-8")
            for blob in (raw, "".join(etree.fromstring(z.read(n)).itertext())):
                assert not re.search(r"ME\s*467|trailer|parking|group[\s_-]*18|Hybrid A\*|TV-LQR|Zhongqiang|Yilin|Jinyang|Zhou Zhen",blob,re.I),n
    for surface in [*deck.slide_masters,*deck.slide_layouts,*deck.slides]:
        for sh in surface.shapes:
            assert sh.left>=0 and sh.top>=0 and sh.left+sh.width<=deck.slide_width+1 and sh.top+sh.height<=deck.slide_height+1, (surface.part.partname,sh.name,sh.left,sh.top,sh.width,sh.height)
            num_shapes+=1
    for i,s in enumerate(deck.slides,1):
        assert s.has_notes_slide and len(s.notes_slide.notes_text_frame.text)>60, i
        assert any(COURSE in sh.text for sh in s.shapes if sh.has_text_frame),i
        visible=[sh for sh in s.shapes if sh.has_table or sh.shape_type==MSO_SHAPE_TYPE.PICTURE
                 or (sh.has_text_frame and sh.text.strip())]
        # Card backplates, accent stripes and native layout chrome intentionally
        # underlay content. All text, tables and research figures must be disjoint.
        for a,b in combinations(visible,2):
            dx=min(a.left+a.width,b.left+b.width)-max(a.left,b.left)
            dy=min(a.top+a.height,b.top+b.height)-max(a.top,b.top)
            assert dx<=2 or dy<=2,(i,a.name,b.name,dx,dy)
            pairs+=1
        for sh in s.shapes:
            if sh.shape_type!=MSO_SHAPE_TYPE.PICTURE:
                continue
            name=sh.name.removeprefix("Figure | ")
            png=(PROJECT/"figures"/(name+".png")).read_bytes()
            assert hashlib.sha256(png).digest()==hashlib.sha256(sh.image.blob).digest()
            assert not any((sh.crop_left,sh.crop_right,sh.crop_top,sh.crop_bottom))
            with Image.open(BytesIO(png)) as im:
                err=abs(sh.width/sh.height-im.width/im.height)
            max_ratio_error=max(max_ratio_error,err)
            assert err<.01,(name,err)
            found.append(name)
    assert found==FIGURES
    print(f"PASS: {len(parts)} XML/relationship parts clean; 13 notes panes; {num_shapes} top-level shapes in bounds; "
          f"{pairs} disjoint foreground pairs; 5 byte-identical unclipped figures; max aspect error {max_ratio_error:.9f}.")


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--template",type=Path,default=REFERENCE)
    ap.add_argument("--audit-only",action="store_true")
    args=ap.parse_args()
    if not args.audit_only:
        build(args.template)
    audit()
