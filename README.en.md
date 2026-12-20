# AI-teacher v1.0

An agent skill that actually teaches people to use AI: diagnose, plan a path, coach with practice, ship real work, verify with scripts, and track long-term capability growth.

Formerly a video-editing coach (v0.6.1). In v1.0 the editing, rewriting, split-series and review material is kept as practical modules under the content-creation route.

## Five modules

| Module | Responsibility |
|---|---|
| 01 Diagnosis | Basics, goals, industry, needs, current capability |
| 02 Personalized pathways | Pick a route that fits the user's goal |
| 03 Practice coach | Demo, guided practice, correction, acceptance |
| 04 Long-term growth | Capability profile, evidence, progress |
| 05 Service matching | Training, consulting, enterprise delivery needs |

## Six routes

R1 AI literacy / R2 Office productivity & automation / R3 Content creation & short video / R4 Agents & workflows / R5 AI business & side projects / R6 Enterprise AI adoption. Routes can be combined; they are capability domains, not a course checklist.

## Teaching engine

Diagnose → set goal → explain principles → demo → guided practice → independent work → project acceptance → capability assessment → next step.

Four modes: guided (beginners), practice (user operates), expert collaboration (experienced users), project (real business goal). Switch any time.

Acceptance has three tiers: must pass / suggested improvement / advanced challenge. Capability levels L0 know → L1 follow → L2 independent → L3 transfer → L4 design. No independent reproduction, no level upgrade.

## Install

```bash
npx skills add dadhabi/ai-longge-skills --skill ai-teacher -g -y
# or
git clone https://github.com/dadhabi/ai-longge-skills.git ~/.claude/skills/ai-teacher
```

Open a new session and say "给我做一次 AI 学习诊断" ("give me an AI learning diagnosis") or just describe the real task you want AI to help with.

## Verification

| Command | Checks |
|---|---|
| `python scripts/lint_repo.py .` | Repo structure, frontmatter, links, 90-line bank, service config |
| `python scripts/doctor.py --json --strict` | 9 environment checks |
| `python scripts/verify_mission.py <m1\|m2\|m2s\|m3\|m4\|brainstorm\|quiz>` | 8 kinds of practical deliverables |
| `python scripts/verify_profile.py <file> --type <profile\|progress\|project\|assessment\|service>` | Growth records and three-tier acceptance |
| `python scripts/quiz_score.py --answers "..."` | Optional 16-question diagnostic quiz |

Python 3.8+, stdlib only. `m1` verification needs ffprobe in PATH.

## Design rules

- Teaching effect over feature count; real capability over step checklists; long-term growth over one-shot delivery.
- One question per message by default, but independent facts may be collected together when that saves the user time.
- Facts stated by the user, observed performance and coach inferences are recorded separately.
- Script verdicts only, never "looks good". No fabricated results, references or test status.
- Enterprise data: desensitize, minimize uploads, human checkpoints for high-impact actions.
- Teaching and sales are separated. Service matching only starts when the user asks; fee/case/effect unknown items are marked 待确认 (to be confirmed). No income promises, no paid offers to minors.

## Architecture & migration

- [docs/architecture.md](docs/architecture.md)
- [docs/MIGRATION-v0.6.1-to-v1.0.md](docs/MIGRATION-v0.6.1-to-v1.0.md)
- [references/module-index.md](references/module-index.md)

The MB brainstorming module is adapted from obra/superpowers (MIT, Jesse Vincent).

## License

MIT
