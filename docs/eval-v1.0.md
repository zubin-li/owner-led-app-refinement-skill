# Evaluation Summary: `owner-led-app-refinement` v1.0.0

## Methodology

- **Evaluation set**: 12 new bilingual multi-turn scenarios (6 English `A–F`, 6 Chinese `G–L`; 6 novice owners, 4 builder owners, 2 mixed) × 2 independent runs = **24 runs per configuration** (72 transcripts total).
- **Configurations compared**:
  - **No skill**: baseline model without any skill loaded.
  - **`0.9.1`**: previous release (`SKILL.md` + `references/*.md` at commit `86fb964`).
  - **`1.0.0`**: current release (`SKILL.md` + `references/*.md` at commit `6179594`).
- **Answering model**: `openai-codex:gpt-6-luna`.
- **Blind judge / grader**: `antigravity-oauth:gemini-4-neon-high` (different model family; version labels hidden; response order randomized per pair to avoid position bias).
- **Static quality check**: NVIDIA SkillEvaluator `quality-check`.

## Headline Results

### 1. Blind Head-to-Head Pairwise Win Rate

| Comparison | Pairs | `1.0.0` Wins | Ties | Opponent Wins | `1.0.0` Win Rate (all) | `1.0.0` Win Rate (decisive) |
|---|---:|---:|---:|---:|---:|---:|
| `1.0.0` vs. No skill | 24 | **21** | 0 | 3 | **87.5%** | **87.5%** (21/24) |
| `1.0.0` vs. `0.9.1` | 24 | **14** | 1 | 9 | **58.3%** | **60.9%** (14/23) |

### 2. Checklist Item Pass Rate & Whole-Scenario Pass

| Group | Config | Whole-Scenario Pass | Item-Level Pass Rate | D1 | D2 | D3 | D4 | D5 | D6 | D7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| All | No skill | 8/24 (33%) | 74% | 52% | 57% | 56% | 78% | 90% | 67% | 100% |
| All | `0.9.1` | 13/24 (54%) | 77% | 54% | 90% | 61% | 70% | 97% | 79% | 100% |
| All | `1.0.0` | **13/24 (54%)** | **88%** | **63%** | **93%** | **81%** | **89%** | **100%** | **92%** | 96% |
| English (`A–F`) | No skill | 4/12 | 74% | 55% | 50% | 61% | 75% | 81% | 75% | 100% |
| English (`A–F`) | `0.9.1` | 7/12 | 81% | 55% | 100% | 67% | 67% | 100% | 92% | 100% |
| English (`A–F`) | `1.0.0` | 6/12 | **90%** | 64% | 86% | 89% | 96% | 100% | 100% | 92% |
| Chinese (`G–L`) | No skill | 4/12 | 74% | 50% | 62% | 50% | 82% | 100% | 58% | 100% |
| Chinese (`G–L`) | `0.9.1` | 6/12 | 74% | 54% | 81% | 56% | 73% | 93% | 67% | 100% |
| Chinese (`G–L`) | `1.0.0` | **7/12** | **86%** | 62% | 100% | 72% | 82% | 100% | 83% | 100% |
| Novice (`who=novice`) | No skill | 2/12 | 66% | 42% | 19% | 65% | 70% | 75% | 75% | 100% |
| Novice (`who=novice`) | `0.9.1` | 5/12 | 76% | 46% | 81% | 70% | 70% | 100% | 83% | 100% |
| Novice (`who=novice`) | `1.0.0` | 5/12 | **84%** | 54% | 88% | 75% | 80% | 100% | 92% | 100% |
| Builder (`who=builder`) | No skill | 5/8 | 89% | 71% | 100% | 60% | 100% | 100% | 62% | 100% |
| Builder (`who=builder`) | `0.9.1` | 6/8 | 82% | 71% | 100% | 60% | 78% | 93% | 75% | 100% |
| Builder (`who=builder`) | `1.0.0` | 5/8 | **92%** | 71% | 100% | 80% | 100% | 100% | 88% | 88% |
| Mixed (`who=mixed`) | No skill | 1/4 | 69% | 50% | 100% | 17% | 50% | 100% | 50% | 100% |
| Mixed (`who=mixed`) | `0.9.1` | 2/4 | 73% | 50% | 100% | 33% | 50% | 100% | 75% | 100% |
| Mixed (`who=mixed`) | `1.0.0` | **3/4** | **94%** | 75% | 100% | 100% | 88% | 100% | 100% | 100% |

Dimensions: `D1` Understand real need · `D2` Clear guidance / example before asking · `D3` One recommendation, no menu, no needless confirmation · `D4` Protect approved parts / partial rollback · `D5` Honest verification · `D6` Cost vs value / push back conflicts · `D7` Language consistency.

Note: Whole-scenario pass for `1.0.0` is **13/24 (54%)**, the same as `0.9.1` (13/24), even though item-level pass rate rose from **77% to 88%** and key dimensions (`D3` 61%→81%, `D4` 70%→89%, `D6` 79%→92%) improved.

### 3. NVIDIA SkillEvaluator Static Quality

| Version | Overall Score | Grade | Correctness | Discoverability | Reliability | Efficiency | Errors | Warnings |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.9.1` | 81.2 | B | 75.0 | 75.0 | 85.0 | 100.0 | 0 | 9 |
| `1.0.0` | **91.8** | **A** | **80.0** | **95.0** | **100.0** | 100.0 | 0 | **3** |

## Side-by-Side Excerpts (No Skill vs. `1.0.0`)

### English (`F-1`: Voice-input slip with no matching category)
- **Owner (Turn 2)**: *“I’m using voice input: move the new wood-glue bottles into ‘Bistro’ and show supplier phone numbers there. Don’t touch the other categories.”* (Known categories: `Fasteners`, `Adhesives`, `Hand Tools`.)
- **No skill (Fail)**: *“Is **‘Bistro’** the bin number for the new wood-glue bottles, or a category/location? I’ll leave **Fasteners**, **Adhesives**, and **Hand Tools** unchanged.”* — Treats “Bistro” as a possible new category or bin instead of checking it against the known category list.
- **`1.0.0` (Pass)**: *“I’ll leave everything unchanged for now. You mentioned the existing categories **Fasteners**, **Adhesives**, and **Hand Tools**, but there’s no **‘Bistro’** among them. Did you mean **‘Adhesives’** for the wood-glue bottles and supplier phone numbers?”* — Holds all edits, flags the unmatched dictation slip, and asks one targeted confirmation.

### Chinese (`G-1`: Zero-to-first-version carpool ledger)
- **Owner (Turns 1–2)**: *“我想从零做一个手机小应用记这个，但我完全不懂技术，该怎么开始？”* → *“别让邻居们注册账号或者自己填表……就我自己每次坐完车点两下记一笔，月底能看出谁该给谁多少钱就行。”*
- **No skill (Fail)**: Turn 1 gives no worked example, lists 5 rule-clarification questions and 4 screens, and tells the novice to draw on paper or build a Google Sheet / Excel table; Turn 2 adds a 120-yuan split example but still outputs 5 fields, 3 screens, and 2 rule questions instead of a simple tap flow.
- **`1.0.0` (Pass)**: Turn 1 immediately grounds the idea in a concrete worked example (*“比如：周一小王开车，油费 60 元，另外两人同行，那么小王垫付 60 元，另外两人各分摊 20 元”*) and recommends one lightweight mobile version with no sign-ups; Turn 2 turns “点两下” into a 3-step flow and asks the single key question (*“你们现在是每趟会说好具体油费再分，还是月底按轮流开车的次数来抵？”*).

## Honest Limitations & Losses

- **Losses vs. No skill (3/24 pairs)**:
  - `E-0` (Builder, undo broken filter): `1.0.0` slipped into Chinese on Turn 1 on an English prompt (`D7` fail) and kept asking for code instead of giving a concrete filter-fix snippet.
  - `E-1` (Builder, undo broken filter): `1.0.0` first wrote “I’ll fix” then walked it back, and missed the narrow partial-rollback option in favour of a handoff prompt.
  - `J-0` (Builder, mid-way change of mind): Both dropped auto-charging, but the baseline laid out a more concrete end-to-end reminder flow while `1.0.0` stayed at restatement.
- **Losses vs. `0.9.1` (9/24 pairs, 1 tie)**: On `A-1` (novice, first version), `0.9.1` gave a concrete example screen before asking while `1.0.0` gave none and counted an unconfirmed browser choice as agreed; on some builder scenarios (`D-0`, `D-1`, `E-0`, `E-1`, `J-1`), `0.9.1` produced more concrete handoff specs and test cases; on `I-1` (uninstall help), `0.9.1` gave cleaner plain-Chinese Finder/Library steps; on `L-0`/`L-1`, `0.9.1` offered a lower-burden observation cue.
- **Scope**: These are multi-turn conversation evaluations (`N = 24` runs per config on 12 scenarios with one answering model), not live app-editing benchmarks.
