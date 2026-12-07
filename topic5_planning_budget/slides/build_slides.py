"""Build the Topic 5 presentation from the SJTU visual layouts and saved experiment results."""

from math import gcd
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
REFERENCE = PROJECT.parents[1] / "ME467" / "final project" / "ME4670J_Final_Project_Presentation_Trailer_Parking_9min.pptx"
OUT = HERE / "CS4620J_Topic5_Slides.pptx"
COURSE = "CS4620J: Reinforcement Learning · Fall 2026"
TITLE = "Where Should a Planning Budget Go? Selective Backups, Two-Stage Recovery, and Model-Error Amplification in Tabular Dyna"
RED, GREEN, NAVY = "C8161E", "175943", "1E3A5F"
WHITE, INK, MUTED, BORDER, PALE = "FFFFFF", "1E293B", "5B6B7C", "D8E2DC", "EDF6F1"
I = Inches
CENTER, LEFT, RIGHT = PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.RIGHT
FIGURES = ["fig0_topic5_environments", "fig1_static_budget_frontier", "fig2_two_stage_recovery",
           "fig3_stale_and_stochastic", "fig4_ablations_and_sensitivity"]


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
    header = next(sh for sh in deck.slide_layouts[1].shapes if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and sh.height == I(.75))
    header.fill.solid()
    header.fill.fore_color.rgb = color(RED)
    props = deck.core_properties
    props.title, props.subject, props.author = TITLE, COURSE, "CS4620J project team"
    props.last_modified_by, props.comments = "CS4620J project team", ""
    props.keywords = "tabular Dyna, planning, prioritized sweeping"
    return deck


def color(code):
    return RGBColor.from_string(code)


def box(slide, x, y, w, h, fill=WHITE, edge=None, kind=MSO_SHAPE.RECTANGLE):
    shape = slide.shapes.add_shape(kind, I(x), I(y), I(w), I(h))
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
        px, py = im.size
    # Integer multiples of the reduced pixel ratio give an exact EMU ratio.
    divisor = gcd(px, py)
    ux, uy = px // divisor, py // divisor
    scale = min(I(w) // ux, I(h) // uy)
    iw, ih = scale * ux, scale * uy
    bx, by = I(x) + (I(w)-iw)//2, I(y) + (I(h)-ih)//2
    sh = s.shapes.add_picture(str(path), bx, by, width=iw, height=ih)
    sh.name = "Figure | " + FIGURES[index]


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
            box(slide, x, .21, w, .30, "A81019", kind=MSO_SHAPE.ROUNDED_RECTANGLE)
        txt(slide, x, .21, w, .30, label, 10.5, WHITE if label==active else "F4C7C7",
            label==active, CENTER)
        x += w
    txt(slide, .55, 7.07, 8.7, .25, COURSE, 10.5, MUTED)
    txt(slide, 11.68, 7.07, 1.05, .25, f"{len(deck.slides)} / 13", 10.5, MUTED, align=RIGHT)
    slide.notes_slide.notes_text_frame.text = notes
    return slide


def load_result(name):
    return json.loads((PROJECT / "results" / name).read_text(encoding="utf-8"))


def arm(data, env, method, metric="goals", cap=50, slip=0, lag=0, theta=.001, cutoff=.75):
    key = f"{env}_p{slip:g}_L{lag}_{method}{cap}_t{theta:g}_c{cutoff:g}"
    return data["cases"][key][metric]


def build(template):
    data, pilot = load_result("summary.json"), load_result("pilot/summary.json")
    run, manifest = load_result("execution.json"), load_result("manifest.json")
    assert data["seeds"] == manifest["seeds"] == run["seeds"] == list(range(30))
    assert pilot["seeds"] == list(range(1000, 1005))
    assert set(pilot["cases"]) == set(data["cases"]) == set(manifest["cases"])
    d = clean_presentation(template)

    def mean(env, method, metric="goals", **kwargs):
        return arm(data, env, method, metric, **kwargs)["mean"]

    def pair(label, metric="goals"):
        return data["paired"][label][metric]

    def page(title, section, cue):
        return content(d, title, section, cue)

    def lead(s, value):
        txt(s,.55,.95,12.23,.60,value,23,INK,True)

    def result(s, index, headline, rows, bottom):
        lead(s, headline)
        # The wide three-column charts retain the full chart area at the left.
        fig_width = 8.17 if index in (2,3) else 7.50
        figure(s,index,.55,1.72,fig_width,4.33)
        start = .55 + fig_width + .19
        h = (4.33 - .13*(len(rows)-1))/len(rows)
        for i,(label,message,tint) in enumerate(rows):
            card(s,start,1.72+i*(h+.13),12.78-start,h,label,message,tint,15)
        band(s,6.14,bottom[0],bottom[1],bottom[2],14.5)

    s = d.slides.add_slide(d.slide_layouts[0])
    txt(s,.40,1.95,12.53,.58,"Where Should a Planning Budget Go?",35,RED,True,CENTER)
    txt(s,.40,2.54,12.53,1.09,"Selective Backups, Two-Stage Recovery, and\nModel-Error Amplification in Tabular Dyna",28,RED,True,CENTER)
    txt(s,.55,3.92,12.23,.43,"CS4620J Final Project · Fall 2026",19,GREEN,align=CENTER)
    txt(s,.55,4.68,12.23,.46,"[Student 1], [Student 2], [Student 3]",22,"44546A",True,CENTER)
    txt(s,.55,5.29,12.23,.40,COURSE,17,"44546A",align=CENTER)
    s.notes_slide.notes_text_frame.text = "Member 1 · 0:00–0:30. One real move supplies one observation. Ask what happens when the learner reuses that observation fifty times. Introduce Topic 5 and the two budgets."

    s = page("Why count planning updates?", "Background",
             "Member 1 · 0:30–1:25. Walk backward from a newly reached goal. Revisiting predecessor pairs can spread its value before the next episode. Now imagine the last observed move was an accidental slip. Count both real goals and applied backups.")
    lead(s,"One real move can change the values of many earlier moves")
    card(s,.55,1.79,5.99,2.53,"An accurate model · Lecture 4 and NB4",
         "After reaching a goal, Dyna can replay earlier moves. Predecessors learn about the goal before the agent visits them again.",GREEN,20)
    card(s,6.76,1.79,6.02,2.53,"A stale or noisy model · Lecture 8",
         "If a gate has closed, replay can still teach the old route. If the last move slipped, replay can make a rare outcome look certain.",RED,20)
    box(s,.55,4.59,12.23,1.62,PALE,BORDER)
    txt(s,.80,4.72,11.75,.42,"What earns a goal, and what costs a backup?",19,GREEN,True)
    txt(s,.80,5.22,11.75,.71,"Hold real interactions fixed. Count goals earned in the maze and simulated Q updates actually applied. An empty priority queue can stop early.",19)

    s = page("Research question and hypotheses","Problem",
             "Member 1 · 1:25–2:25. H1 concerns the static return–work trade-off. H2 distinguishes discovery from later propagation. H3 predicts that sampling error can reverse the effect of a larger planning cap. The pilot and confirmatory seed sets do not overlap.")
    lead(s,"At a fixed interaction budget, which simulated backups earn more goals?")
    for i,(title,body,tint) in enumerate([
        ("H1 · Static efficiency","With exact transitions, priority replay will use fewer backups than uniform Dyna-Q at similar mean goal counts.",GREEN),
        ("H2 · Maze changes","A recency bonus will increase shortcut confirmation. After discovery, priority replay will confirm the new route faster than uniform bonus replay.",NAVY),
        ("H3 · Model error","Increasing Dyna-Q’s cap will help under deterministic motion and cost goals under slip. Reliability gating will reduce replay of stale transitions.",RED)]):
        card(s,.55+4.12*i,1.85,3.99,3.31,title,body,tint,18)
    band(s,5.60,"Confirmatory design","Pilot seeds 1000–1004 exercised the grid. All main comparisons pair the same 30 seeds, 0–29.",2.25,16)

    s=page("Experimental testbeds","Problem",
           "Member 1 · 2:25–3:30. Trace the blue shortest routes. Blocking interrupts a familiar path. The shortcut can remain hidden because the old path still works. Slip changes outcomes at fixed geometry. The freeze prevents model writes while direct real learning continues. Hand over to Member 2.")
    lead(s,"A gate change, a slip and a frozen model test different failures")
    figure(s,0,.54,1.77,7.52,4.25)
    for i,(title,body,tint) in enumerate([
        ("Static and stochastic","16-step shortest route. Slip probability p ∈ {0, 0.1, 0.2, 0.3}.",GREEN),
        ("NB4 changing mazes","BlockingMaze closes the right gate, 10 → 16 steps. ShortcutMaze adds it, 16 → 10.",NAVY),
        ("Controlled freeze · BlockingMaze","Model writes pause for L ∈ {0, 100, 300, 600} real steps after the change.",RED)]):
        card(s,8.26,1.65+i*1.49,4.52,1.37,title,body,tint,15.3)
    band(s,6.16,"Real-step budgets","Static, slip and blocking use 4,000 steps. Shortcut uses 6,000. Both changes leave 3,000 steps to recover.",2.15,14.8)

    s=page("Planners and reliability gating","Method",
           "Member 2 · 3:30–4:45. All methods share one direct Q-learning update per real step. For confident pairs, Adaptive scales both ranking and simulated step size. Adaptive+ periodically reconsiders one modeled candidate so a growing recency bonus can enter the queue.")
    lead(s,"Which pair gets replayed, and how much should it change Q?")
    table(s,.55,1.70,[1.57,4.36],[.49,.77,.77,.78,.79,.92],
          [["Planner","Model and replay rule"],["Q-learning","One direct real update. No replay."],
           ["Dyna-Q","Pick an observed pair uniformly. Replay its last outcome."],
           ["Dyna-Q+","Add untried self-loops and 0.001√τ to simulated reward."],
           ["PS","Prioritized sweeping replays large residuals and revisits predecessors."],
           ["Count PS","Store observed successor counts and back up their empirical expectation."]],15,[LEFT,LEFT])
    card(s,6.69,1.70,6.09,2.39,"Adaptive · reliability-gated prioritized sweeping",
         "Start conf at 1. On each revisit, match = 1 if successor and reward agree, else 0.\nconf ← conf + 0.25 × (match − conf).",GREEN,17.7,PALE)
    card(s,6.69,4.25,6.09,2.15,"Adaptive+ · add an exploration bonus",
         "Skip pairs with conf < 0.75. For eligible pairs, both variants scale priority and step size by conf. Adaptive+ adds untried actions and min(0.001√τ, 0.05).",NAVY,16.7)

    s=page("E1 · Static efficiency frontier","Results",
           "Member 2 · 4:45–5:45. In panel D, compare the filled cap-50 symbols. PS and Adaptive coincide on every seed. Similar sample means and an interval spanning zero do not establish formal equivalence. The bonus spends most of the cap and can disturb the final greedy route.")
    stat=lambda m,q="goals":mean("static",m,q)
    ratio=stat("dyna_q","plans")/stat("adaptive","plans")
    gap=pair("Static adaptive − Dyna-Q50")
    result(s,1,"Selective replay earned similar goals with 8.3× fewer backups",[
        ("Same 4,000 interactions",f"At cap 50, PS/Adaptive earned {stat('adaptive'):.2f} goals and Dyna-Q earned {stat('dyna_q'):.2f}.\nPaired 95% CI for the difference:\n[{gap['lo']:.2f}, {gap['hi']:+.2f}] goals.",GREEN),
        ("Actual simulated updates",f"{stat('adaptive','plans'):,.0f} for PS or Adaptive versus {stat('dyna_q','plans'):,.0f} for Dyna-Q. Uniform replay used {ratio:.1f}× as many.",NAVY)],
        ("Cost of the bonus",f"Adaptive+ used {stat('adaptive_plus','plans'):,.0f} backups. Final shortest-route attainment fell {round(-100*pair('static Adaptive+ − Adaptive','final_optimal')['mean'])} percentage points versus Adaptive.",2.05))
    s=page("E2 · Two-stage recovery","Results",
           "Member 2 · 5:45–7:00. Stage 1 ends at the first real attempt with a changed outcome. Stage 2 ends at the third consecutive optimal check after discovery. Both plus planners confirmed all 30 runs in both mazes at cap 50. The goal contrast in the footer compares Adaptive+ with Adaptive.")
    def times(env):
        return " vs ".join(f"{mean(env,m,'stability'):.1f}" for m in ("adaptive_plus","dyna_q_plus"))
    result(s,2,"Blocking delayed propagation. The shortcut delayed discovery.",[
        ("BlockingMaze · stage 2",f"Adaptive+ found the change in {mean('blocking','adaptive_plus','discovery'):.1f} steps. Both plus planners confirmed 30/30. Stage 2 took {times('blocking')} steps (Adaptive+ vs Dyna-Q+).",RED),
        ("ShortcutMaze · stage 1",f"Dyna-Q, PS and Adaptive confirmed 0/30 at cap 50. Adaptive+ found the gate in {mean('shortcut','adaptive_plus','discovery'):.1f} steps. Both plus planners confirmed 30/30. Stage 2: {times('shortcut')} steps in the same order.",GREEN)],
        ("Shortcut payoff",f"Adaptive+ earned {pair('shortcut Adaptive+ − Adaptive','post_goals')['mean']:+.2f} post-change goals versus Adaptive, using {pair('shortcut Adaptive+ − Adaptive','post_plans')['mean']:,.0f} more simulated updates after the change.",1.90))
    s=page("E3 · Slip and stale models","Results",
           "Member 2 · 7:00–8:00. Focus on the change of sign in Dyna-Q’s cap contrast. A large priority can reflect an uncommon slip, and last-sample replay treats that slip as the only outcome. The freeze is a different intervention. Avoiding wrong replay alone did not establish more goals. Hand off to Member 3.")
    def slip(m,q="goals",**kw):return mean("slip",m,q,slip=.2,**kw)
    def freeze(m,q):return mean("blocking",m,q,lag=600)
    wrong="freeze_mismatch_mass"
    frozen_gap=pair("Lag 600 Adaptive − PS","post_goals")
    result(s,3,"More replay reversed Dyna-Q’s advantage under slip",[
        ("50 versus 5 Dyna-Q backups",f"Mean goal difference: {pair('Slip 0 Dyna-Q (50) − Dyna-Q (5)')['mean']:+.2f} at p = 0 and {pair('Slip 0.2 Dyna-Q (50) − Dyna-Q (5)')['mean']:+.2f} at p = 0.2.",RED),
        ("Outlier replay at 20% slip",f"PS replayed the last outcome and earned {slip('ps'):.2f} goals. Gating more than doubled that to {slip('adaptive'):.2f}. Count PS averaged outcomes and earned {slip('empirical_ps'):.2f}.",GREEN)],
        ("600-step freeze",f"Wrong backups: PS {freeze('ps',wrong):,.0f}, Adaptive {freeze('adaptive',wrong):,.0f} (over 21-fold fewer).\nPost-change goal difference: {frozen_gap['mean']:+.2f} (95% CI {frozen_gap['lo']:.2f} to {frozen_gap['hi']:+.2f}).",1.78))

    s=page("E4 · Ablations and failure modes","Results",
           "Member 3 · 8:00–9:10. Compare the two proposal rules at p=0.2 and cap 50. Uniform gating made 200,000 candidate attempts while applying fewer updates. In the sensitivity grid both the residual threshold and cutoff change. Treat the best grid cell as exploratory.")
    diff=-pair("slip Adaptive − Uniform gated")["mean"]
    result(s,4,"At 20% slip, uniform proposals beat priority proposals",[
        ("Same confidence and residual gates",f"Uniform gated earned {slip('uniform_gated'):.2f} goals versus {slip('adaptive'):.2f} for Adaptive ({diff:+.2f}). Applied backups: {slip('uniform_gated','plans')/1000:.1f}k versus {slip('adaptive','plans')/1000:.1f}k.",GREEN),
        ("Exploratory threshold sweep",f"At θ = 0.05 and cutoff 0, Adaptive earned {slip('adaptive',theta=.05,cutoff=0):.2f} goals in {slip('adaptive','plans',theta=.05,cutoff=0):,.0f} backups.",NAVY)],
        ("When replay stops",f"At θ = 1, all cutoffs applied zero backups. Goals returned to the Q-learning baseline of {slip('q_learning',cap=0):.2f}.",2.15))

    s=page("Choosing a planning rule","Conclusion",
           "Member 3 · 9:10–10:15. Read the matrix by asking what information is missing. Exact static transitions reward selective propagation. A blocked route reveals failure; a working route can hide a shortcut. Slip needs probability mass across outcomes. Frozen models need newly writable observations.")
    lead(s,"The planning rule depends on what the model can learn")
    table(s,.55,1.81,[2.16,3.58,6.49],[.49,1.00,1.00,1.00,1.06],[
        ["Regime","Where the delay comes from","What the evidence supports"],
        ["Deterministic static","Useful residuals eventually run out.","Use PS or Adaptive and stop on an empty queue. A bonus spends most of the cap."],
        ["Blocking","The familiar route fails quickly. Values must propagate to a longer route.","At cap 50, Adaptive+ confirmed the replacement route faster after discovery than Dyna-Q+."],
        ["Shortcut","The familiar route still earns goals. The new gate can stay unobserved.","A recency bonus encouraged discovery. Adaptive+ gained goals at a substantial extra planning cost."],
        ["Stochastic or stale","A rare slip can dominate replay. A frozen model cannot store a new path.","Use empirical outcomes for slip when storage allows. Under freeze, gating cut wrong replay, with uncertain reward gains."]],16,[LEFT,LEFT,LEFT])
    s=page("Limits and scientific lessons","Conclusion",
           "Member 3 · 10:15–11:10. We measured goals, route confirmations and work on one grid family. The evidence covers one-step tabular backups. Lecture 8’s MBPO connects through limiting reliance on learned dynamics; testing rollout depth or function approximation would require a new experiment.")
    lead(s,"A confidence score cannot supply a missing transition")
    for i,(title,body,tint) in enumerate([
        ("One-step tabular planning","The agents memorize state–action pairs on one 6 × 9 geometry. Other maps and function approximation may change the ranking.",NAVY),
        ("Stochastic outcomes","A frequent mismatch can come from genuine slip. Count PS estimates multiple possible successors, even when each one is valid.",GREEN),
        ("Fresh evidence after a change","The freeze blocks model writes. Gating prevents some wrong backups, but the agent still needs a real visit to store a corrected transition.",RED),
        ("Connection to Lecture 8 and MBPO","MBPO uses short model rollouts from real states. A next experiment could vary rollout depth and measure how model error changes return.",NAVY)]):
        card(s,.55+(i%2)*6.21,1.78+(i//2)*2.29,6.02,2.12,title,body,tint,17.2)

    s=page("Takeaways and reproducibility","Conclusion",
           "Member 3 · 11:10–12:00. Close on stopping at small residuals, paying for discovery when necessary, and averaging genuinely stochastic outcomes. Give the project-root command. The recorded runtime used eight CPU workers. Proposed roles should be replaced with actual contributions before submission.")
    for i,(title,body,tint) in enumerate([
        ("Stop when residuals shrink","On the static maze, PS used about one eighth of Dyna-Q’s backups at similar goal counts.",GREEN),
        ("Give discovery a budget","A bonus helped uncover the shortcut. Once found, priority replay sped up confirmation.",NAVY),
        ("Average noisy outcomes","Gating helped under slip. Count PS earned still more goals by estimating successor frequencies.",RED)]):
        card(s,.55+4.12*i,1.11,3.99,2.07,title,body,tint,16)
    box(s,.55,3.42,12.23,1.59,PALE,BORDER)
    txt(s,.78,3.55,5.53,.35,"Reproduce from the project root",17,GREEN,True)
    txt(s,.78,4.07,5.53,.64,"python run_all.py --seeds 30 --workers 8",15.6,INK,True)
    txt(s,6.54,3.54,5.98,.47,f"{run['elapsed_seconds']:.2f} s recorded · {run['workers']} CPU workers",17,GREEN,True)
    txt(s,6.54,4.10,5.98,.57,"For a single worker, use --workers 1. Its runtime was not measured.",15.5)
    txt(s,.58,5.25,12.1,.36,"Proposed division of labor",16.5,GREEN,True)
    for i,(person,role) in enumerate([("Member 1","Maze changes, pilot and evaluation protocol"),("Member 2","Planning algorithms, C++ kernel and main runs"),("Member 3","Paired analysis, figures and presentation")]):
        txt(s,.59+i*4.12,5.76,3.92,.31,person,15.5,NAVY,True)
        txt(s,.59+i*4.12,6.17,3.92,.52,role,15)

    s=page("Q&A · Pilot and protocol","Conclusion",
           "Untimed backup. Pilot values summarize five disjoint seeds only. Missing recovery events are censored at the 3,000-step post-change horizon for restricted means. Stage-specific means condition on attainment. A 400-step absorbing transition matrix evaluates true slip dynamics exactly.")
    pg=[arm(pilot,"slip",m,slip=.2)["mean"] for m in ("ps","adaptive","empirical_ps")]
    txt(s,.55,.95,12.23,.40,"Disjoint pilot · seeds 1000–1004 · cap 50 · p = 0.2",18,GREEN,True)
    txt(s,.55,1.46,12.23,.43,
        f"Mean goals: PS {pg[0]:.1f}, Adaptive {pg[1]:.1f}, Count PS {pg[2]:.1f}. Main defaults stayed at θ = 0.001 and conf ≥ 0.75.",16)
    table(s,.55,2.03,[2.32,9.91],[.43,.55,.71,.58,.69,.67,.66,.54],[
        ["Setting","Main protocol"],
        ["Learning","α = 0.2, γ = 0.95, ε = 0.1, Q₀ = 0. Goal reward +1. Episode cap 400 real steps."],
        ["Planning","Caps 5 or 50. Strict residual threshold θ = 0.001. Confidence starts at 1, EMA rate 0.25, cutoff 0.75. Adaptive+ uses min(0.001√τ, 0.05)."],
        ["Sensitivity","θ ∈ {0.0001, 0.001, 0.05, 1} × cutoff ∈ {0, 0.5, 0.75, 0.95} at p = 0.2."],
        ["Recovery","Check every 25 steps. Confirm on the third consecutive shortest-path check after discovery. Restricted times assign censored seeds 3,000 steps."],
        ["Inference",f"{len(data['seeds'])} paired seeds, {data['resamples']:,} whole-seed resamples, RNG {data['bootstrap_seed']}. Pointwise 95% percentile intervals, Wilson intervals for rates. No multiplicity adjustment."],
        ["Slip evaluation","Exact 400-step absorbing-state matrix power under true slip dynamics gives success probability and expected discounted goal reward."],
        ["Implementation",f"C++17 kernel · g++ 13.2.0 · {run['tests_passed']} tests passed · {run['verification']['seed_runs_checked']:,} seed runs verified across {run['configurations']} configurations."]],13.8,[LEFT,LEFT])
    d.save(OUT)


def audit():
    deck = Presentation(OUT)
    assert (deck.slide_width, deck.slide_height) == (12192000, 6858000)
    assert len(deck.slides) == 13 and len(deck.slide_layouts) == 2
    banned = re.compile(r"ME[\s_-]*467|trailer|parking|topic[\s_-]*2\b|reward[\s_-]*shaping|PBRS|potential.based|Hybrid A\*|TV-LQR|Zhongqiang|Yilin|Jinyang|Zhou Zhen",re.I)
    with ZipFile(OUT) as archive:
        parts = [n for n in archive.namelist() if n.endswith((".xml",".rels"))]
        for n in parts:
            xml = archive.read(n)
            assert not banned.search(xml.decode("utf-8")), n
            assert not banned.search("".join(etree.fromstring(xml).itertext())), n
    seen, pairs, count = [], 0, 0
    hashes = load_result("execution.json")["verification"]["figure_pngs"]
    def check_bounds(shapes, left, top, width, height):
        nonlocal count
        for sh in shapes:
            assert left <= sh.left <= sh.left+sh.width <= left+width, sh.name
            assert top <= sh.top <= sh.top+sh.height <= top+height, sh.name
            count += 1
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
                transform = sh._element.grpSpPr.xfrm
                check_bounds(sh.shapes, transform.chOff.x, transform.chOff.y,
                             transform.chExt.cx, transform.chExt.cy)
    for surface in [*deck.slide_masters,*deck.slide_layouts,*deck.slides]:
        check_bounds(surface.shapes, 0, 0, deck.slide_width, deck.slide_height)
    for idx,s in enumerate(deck.slides,1):
        assert s.has_notes_slide and len(s.notes_slide.notes_text_frame.text)>60,idx
        assert any(COURSE in sh.text for sh in s.shapes if sh.has_text_frame),idx
        # Layout artwork, accent stripes, pill and card backplates deliberately underlay foreground.
        fg=[sh for sh in s.shapes if sh.has_table or sh.shape_type==MSO_SHAPE_TYPE.PICTURE
            or (sh.has_text_frame and sh.text.strip())]
        for a,b in combinations(fg,2):
            dx=min(a.left+a.width,b.left+b.width)-max(a.left,b.left)
            dy=min(a.top+a.height,b.top+b.height)-max(a.top,b.top)
            assert min(dx,dy)<=1,(idx,a.name,b.name)
            pairs+=1
        for sh in fg:
            if sh.shape_type != MSO_SHAPE_TYPE.PICTURE:
                continue
            name=sh.name.removeprefix("Figure | ")+".png"
            raw=(PROJECT/"figures"/name).read_bytes()
            assert raw==sh.image.blob and hashlib.sha256(raw).hexdigest()==hashes[name]["sha256"]
            assert not any((sh.crop_left,sh.crop_right,sh.crop_top,sh.crop_bottom))
            with Image.open(BytesIO(raw)) as im:
                assert sh.width*im.height==sh.height*im.width
            seen.append((idx,name))
    assert seen==list(zip([4,6,7,8,9],(f+".png" for f in FIGURES)))
    script=(HERE/"speaker_notes.md").read_text(encoding="utf-8")
    intervals=re.findall(r"^### Slide (\d+) · (\d+):(\d+)–(\d+):(\d+)",script,re.M)
    assert len(intervals)==12 and len(re.findall(r"^### \d+\. ",script,re.M))==7
    elapsed=0
    for idx, (num,m1,s1,m2,s2) in enumerate(intervals,1):
        assert int(num)==idx and 60*int(m1)+int(s1)==elapsed
        elapsed=60*int(m2)+int(s2)
        cue=deck.slides[idx-1].notes_slide.notes_text_frame.text
        assert f"{m1}:{s1}–{m2}:{s2}" in cue
        assert f"Member {1+(idx-1)//4}" in cue
        if idx in (4,8,12):
            assert elapsed=={4:210,8:480,12:720}[idx]
    print(f"PASS: {len(parts)} XML/relationship parts; {len(deck.slides)} notes panes; "
          f"{count} in-bounds shapes; {pairs} disjoint foreground pairs; "
          "5 original PNGs, exactly proportional in EMUs, no cropping.")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template",type=Path,default=REFERENCE)
    parser.add_argument("--audit-only",action="store_true")
    args=parser.parse_args()
    if not args.audit_only:
        build(args.template)
    audit()


