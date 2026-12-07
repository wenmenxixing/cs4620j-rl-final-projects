# CS4620J: Reinforcement Learning — Final Project Packages

This private repository archives two complete, reproducible mini-research project packages for **CS4620J: Reinforcement Learning (Fall 2026)**:

## Included Packages

| Directory | Topic | Core Deliverables |
|---|---|---|
| `topic2_reward_shaping/` | **Topic 2 · Reward Shaping** (*When Helpful Priors Turn Misleading*) | 7-page paper (`paper/main.pdf`, `main.tex`), 1-page proposal (`proposal/proposal.pdf`), 13-slide SJTU-styled PPTX (`slides/CS4620J_Final_Project_Slides.pptx` + `speaker_notes.md`), 30-seed E1–E4 code, raw results, and 5 vector/PNG figures |
| `topic5_planning_budget/` | **Topic 5 · Planning Budget** (*Where Should a Planning Budget Go?*) | 7-page paper (`paper/main.pdf`, `main.tex`), 1-page proposal (`proposal/proposal.pdf`), 13-slide SJTU-styled PPTX (`slides/CS4620J_Topic5_Slides.pptx` + `speaker_notes.md` + `rendered/`), disjoint pilot + 30 confirmatory seed E1–E4 code, raw results, and 5 vector/PNG figures |

## Quick Reproduction

See each subdirectory's `README.md` for exact reproduction commands, environment requirements, and provenance details:

- Topic 2: `topic2_reward_shaping/README.md` (`python run_all.py --seeds 30`)
- Topic 5: `topic5_planning_budget/README.md` (`python run_all.py --seeds 30`)

## Pre-Submission Checklist

Before submitting either package to the course platform:
1. Replace `[Student 1], [Student 2], [Student 3]` placeholders in `paper/main.tex`, `proposal/proposal.tex`, and the PowerPoint deck.
2. Complete each member's actual contribution and AI-use disclosure in Appendix C of `paper/main.tex`, then recompile `main.pdf`.
