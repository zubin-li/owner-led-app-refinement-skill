<img src="assets/hero.en.svg" width="100%" alt="Owner-Led App Refinement — Say it your way. Your AI builds what you mean.">

<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md)

**Say it your way. Your AI builds what you mean.**

An Agent Skill for non-developer owners building and refining their own app with AI—from the first request through every later revision. It helps you express what you mean, catches voice-input slips, recommends one change, protects what you like and shows you how it checked both.

<p>
<img alt="Release" src="https://img.shields.io/github/v/release/zubin-li/owner-led-app-refinement-skill?style=flat-square&color=173d36&label=release">
<img alt="Agent Skill" src="https://img.shields.io/badge/Agent_Skill-5c8a70?style=flat-square">
<img alt="English and Chinese" src="https://img.shields.io/badge/English_%C2%B7_%E4%B8%AD%E6%96%87-5c8a70?style=flat-square">
<img alt="For app owners" src="https://img.shields.io/badge/for_app_owners-B5452D?style=flat-square">
<img alt="License" src="https://img.shields.io/github/license/zubin-li/owner-led-app-refinement-skill?style=flat-square&color=173d36">
</p>

[**Download v1.0.0 ↗**](https://github.com/zubin-li/owner-led-app-refinement-skill/releases/download/v1.0.0/owner-led-app-refinement-1.0.0.zip)　·　[Install](https://github.com/zubin-li/owner-led-app-refinement-skill#install)　·　[Ten real cases](references/cases.md)　·　[Built from Life Ledger](https://github.com/zubin-li/life-ledger-deep-review)

</div>

<img src="assets/round.en.svg" width="100%" alt="Fictional example: the owner asks to see spending on Today without disturbing the page; the agent replies with one change, what stays and how it will check.">

No code needed on your side. Replies follow your language. [MIT](LICENSE)

## Measured results (v1.0.0)

Evaluated on **12 new bilingual scenarios** (6 English, 6 Chinese) × 2 independent runs = **24 runs per configuration** (`openai-codex:gpt-6-luna` answering; blind judge `antigravity-oauth:gemini-4-neon-high`, version labels hidden and response order randomized per pair). Full tables and honest losses: [v1.0.0 evaluation summary](docs/eval-v1.0.md).

| Metric | Result |
|---|---|
| **Blind head-to-head vs. no skill** | **87.5% win rate** (21 wins / 0 ties / 3 losses) |
| **Blind head-to-head vs. 0.9.1** | **58.3% win rate** (14 wins / 1 tie / 9 losses) |
| **Checklist item pass rate** | **74%** (no skill) → **77%** (0.9.1) → **88%** (1.0.0) |
| **Whole-scenario pass** | **8/24** (no skill) → **13/24** (0.9.1) → **13/24** (1.0.0, same as 0.9.1) |
| **NVIDIA SkillEvaluator static quality** | **81.2/100** (Grade B, 9 warnings) → **91.8/100** (Grade A, 0 errors, 3 warnings) |

<img src="assets/before-after.en.png" width="100%" alt="Before and after on eval scenario F-1: without the skill the agent treats a voice-input slip 'Bistro' as a new category or bin; with v1.0.0 it holds edits, flags the mismatch against Fasteners, Adhesives, and Hand Tools, and asks one targeted confirmation.">

## Try it in one message

After installation, say:

> Use `owner-led-app-refinement`. I want to see spending on Today. I spent ages arranging this page. Show me what you'd change first; don't edit anything yet.

The reply above is the kind of answer to expect: a proposed check, not a claim that the app passed. Here is the real app the example comes from:

<img src="assets/cards.en.png" width="100%" alt="Life Ledger: the owner's Today dashboard on the left and the optional widget library on the right.">

*Two views from the [Life Ledger public demo](https://github.com/zubin-li/life-ledger-deep-review/tree/d53ca439051303163bb8932c5a8e63f4f99ff337/docs/images/demo-preview/en-desktop), cropped and paired. Sample data. Left: the arranged Today page. Right: the widget library where Spending would go. Not before/after screenshots.* [Case 5 and nine other decisions](references/cases.md) explain the reasoning.

## Install

`owner-led-app-refinement · 1.0.0`

[Download the release ZIP](https://github.com/zubin-li/owner-led-app-refinement-skill/releases/download/v1.0.0/owner-led-app-refinement-1.0.0.zip). Extract it into your agent's skills directory. The folder should be named `owner-led-app-refinement` with `SKILL.md` directly inside. GitHub's automatic source archives add a suffix; rename that folder if you use one. Start a fresh session and name the skill as above. If it isn't listed, check the folder nesting first.

With the **Claude Code plugin marketplace**:

```bash
claude plugin marketplace add zubin-li/owner-led-app-refinement-skill
claude plugin install owner-led-app-refinement@owner-led-app-refinement-skill
```

Or inside a Claude Code session: `/plugin marketplace add zubin-li/owner-led-app-refinement-skill` then `/plugin install owner-led-app-refinement@owner-led-app-refinement-skill`.

With the [Skills CLI](https://skills.sh):

```bash
npx skills add zubin-li/owner-led-app-refinement-skill --skill owner-led-app-refinement
```

The skill runs on instructions alone. The optional maintainer tests are not required. Replies follow your language. Your agent still needs access and permission to edit or test an app. Automatic selection varies by client.

## How a conversation changes the fix

| What you say | What the agent should do |
|---|---|
| “The photos feel crowded. Maybe shrink them?” | Find where the last viewing went wrong rather than assume the size is the problem. |
| “It's the button covering faces. Keep the order.” | Drop the resize. Suggest moving the button outside the picture; keep the order and dimensions. |
| “Only for this album.” | Check a second album as well as this one. Don't set a global default. |

When you're unsure, expect a concrete example and at most one question that affects the solution. When you've specified the change and its limits, expect the agent to stop interviewing and work within that scope.

## A counterexample before the first edit

<img src="assets/exception.en.svg" width="100%" alt="Fictional timetable: hiding every repeat hides a room change. Collapse only unchanged repeats instead.">

## A check that actually caught a mistake

Four records need grouping by **month**. Both versions returned two groups. Counting them would have approved the old bug.

| Life Ledger replay | First group | Second group |
|---|---|---|
| [Before · d5b6d76](https://github.com/zubin-li/life-ledger-deep-review/commit/d5b6d766837aec5446c223f348da1481ad9916e5) | Nov 30, **Dec 1, Dec 6** | Dec 7 |
| [After · cfd7e5c](https://github.com/zubin-li/life-ledger-deep-review/commit/cfd7e5cb64dcdca65573e78964220f9839432384) | Nov 30 | **Dec 1, Dec 6**, Dec 7 |

The dates are synthetic. The grouping logic comes from the linked revisions. The [replay](evals/replay.cjs) also exercises layout loading and saving with simulated storage. It doesn't click the UI or establish that this skill caused either fix.

## Works with other skills

This skill is the refinement layer. For the stages it doesn't own it points the agent to mature skills when they're installed, and does a short version when they aren't:

| Stage | Skills it hands off to |
|---|---|
| Idea to first spec | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `interview-me`, `idea-refine`; [buildermethods/bm-skills](https://github.com/buildermethods/bm-skills) `bm-prd-creator` |
| Reviewing an existing screen | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) `design-critique` |
| A new screen | [anthropics/skills](https://github.com/anthropics/skills) `frontend-design`; [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| Planning, coding, debugging | [obra/superpowers](https://github.com/obra/superpowers) `brainstorming`, `writing-plans`, `systematic-debugging` |
| Checking before "done" | `verification-before-completion` (superpowers); `webapp-testing` (anthropics/skills); [phuryn/product-engineering](https://github.com/phuryn/product-engineering) `intended-vs-implemented` |
| Shipping | `shipping-and-launch` (addyosmani/agent-skills); [pwa-review-skill](https://github.com/NexFabric/pwa-review-skill) |

It uses them only when installed, keeps its own way of talking to the owner, and turns their option menus into one recommendation.

For a reproducible bug with no product decision, an approved mockup, translation or installation help, use the relevant specialist directly.

## What was measured

See **Measured results (v1.0.0)** above and [docs/eval-v1.0.md](docs/eval-v1.0.md) for the **v1.0.0** evaluation. Below are **historical 0.9.0 evaluations** kept for reference. Each set had 12 bilingual scenarios, two models and two repetitions per scenario per configuration. An independent model scored the conversations without version labels. Percentages are rubric items passed, not apps fixed.

| Conversation set | No skill | 0.8.0 | 0.9.0 | All criteria passed, in the same order |
|---|---:|---:|---:|---|
| [A · used during revision](evals/bilingual.md) | 73% | 80% | 82% | 7, 6, 13 of 48 |
| B · new scenarios after revision | 68% | 82% | 82% | 5, 5, 8 of 48 |

On B, 0.9.0 gave one clear recommendation more often than 0.8.0 (52% → 67%), but kept fewer prior constraints (93% → 77%) and reported evidence less reliably (82% → 72%). **0.9.1** now calls for rereading the approved state at each correction and pairing every claim with an observation. No new blind run has re-measured that edit on those historical 0.9.0 sets (the v1.0.0 evaluation above includes `0.9.1` on the new 12-scenario set). With only 12 different scenarios per set, a small gap is inconclusive.

The 2026-12-16 runs used Gemini 4 Hydrogen and GPT-6 Luna, judged by GPT-6.1 Sol. Full reference pages were supplied; clients may load less. In a separate selection exercise, each model picked the skill on 36/36 positive trials and 0/36 negative trials (24 generated prompts repeated three times, not 72 distinct prompts). This was a simulated catalog, not a live client test. The public [evaluation notes](evals/README.md) include set A and checks, not raw chats, set B or the model harness.

## Where the method comes from

Distilled from several months of building [Life Ledger](https://github.com/zubin-li/life-ledger-deep-review), a personal journal and finance app, by an owner who doesn't write code: recurring corrections were grouped into decisions and checks. The [cases](references/cases.md) quote short pieces of that feedback, with the owner's consent, to show where each rule came from. They explain the method; they don't prove it works on every project.

Borrowed public practice:

| Source | Used here for |
|---|---|
| [bm-prd-creator](https://github.com/buildermethods/bm-skills) (MIT) | Propose a default with its reason instead of asking an open question |
| [interview-me](https://github.com/addyosmani/agent-skills) (MIT) | Stop interviewing once the next answer is predictable |
| [claude-for-designers](https://github.com/mshadmanrahman/claude-for-designers) (MIT) | Test the empty, error, loading and long-text states |
| [gstack Design Review and QA](https://github.com/garrytan/gstack) | The approved screen is the baseline; re-check the original action with extreme data |
| [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Same-scenario A/B evaluation |

No third-party skills are bundled.

## What's inside

| Path | Read when |
|---|---|
| [`SKILL.md`](SKILL.md) | Always: the entry the agent loads |
| [`references/guiding.md`](references/guiding.md) | The owner can't say what they want, has no data or tech background, lists many fixes, or changes their mind |
| [`references/judgement.md`](references/judgement.md) | Weighing effort, reusing mature products, data meaning, design taste, finding causes |
| [`references/delivery.md`](references/delivery.md) | Protecting approved work, testing, release, other agents, long jobs, moving to more platforms |
| [`references/cases.md`](references/cases.md) | Real problems and the owner's own words |
| [`evals/`](evals/README.md) · [`scripts/check.py`](scripts/check.py) | Maintainers only |

## For maintainers

`python3 scripts/check.py` checks structure, links, size budget, key instructions and scenario pairing; it can't tell whether a model understood anything. [`evals/README.md`](evals/README.md) covers the grader self-test, historical replay and routing tests. Use fictional data only.

## License

[MIT](LICENSE). Please use fictional examples in issues; never attach personal records or chat logs.
