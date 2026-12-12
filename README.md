**English** | [简体中文](./README_CN.md)

# Thinking Machines

**Problem-oriented cognitive protocols, blind-audit scripts, and empirical archives for serious research, non-fiction writing, and high-stakes trade-off analysis with LLMs.**

> **Start with the background essay:** [*I Spent 70,000 Characters Studying AI Narcissism with AI—Only to Find Myself Inside It*](./docs/essays/01-studying-ai-narcissism-with-ai.md) — why "please criticize me" prompts fail, how cross-model consensus misleads, and why even anti-sycophancy rulebooks require isolated blind testing and rule subtraction.

---

## Table of Contents

1. [What Problems Does This Repository Solve?](#1-what-problems-does-this-repository-solve)
2. [Problem-to-Mechanism Routing Map](#2-problem-to-mechanism-routing-map)
3. [Architectural Principles: Why Not Just Use a Longer Prompt?](#3-architectural-principles-why-not-just-use-a-longer-prompt)
4. [Skill I: `anti-ai-structure` — Structural Cleaning, Epistemic Discipline & Blind Diff Auditing](#4-skill-i-anti-ai-structure--structural-cleaning-epistemic-discipline--blind-diff-auditing)
5. [Skill II: `precedent-dialectics` — Historical Trade-Off Anatomy & Structural Transfer](#5-skill-ii-precedent-dialectics--historical-trade-off-anatomy--structural-transfer)
6. [How the Two Skills Work Together](#6-how-the-two-skills-work-together)
7. [Repository Layout & Quick Start](#7-repository-layout--quick-start)
8. [Essays & Changelog](#8-essays--changelog)

---

## 1. What Problems Does This Repository Solve?

When frontier language models are used for humanities and social-science research, analytical long-form writing, or complex design decisions, standard prompt advice (*"be objective," "do not flatter me," "remove AI clichés"*) breaks down against four recurring structural failures:

1. **Silent Fidelity Drift During Revision**  
   Ask an LLM to tighten or polish a rigorous draft, and it routinely replaces plain verbs with bureaucratic padding, imposes symmetrical triplets and *"not X, but Y"* rhetorical frames, tacks on soothing wrap-up endings (*"we may never solve X, yet at least…"*), and—worst of all—silently drops empirical scope qualifiers (*"under condition A," "among sampled cases"*), flips causal weight, or invents unsupported details to make transitions sound smoother. If you ask the same chat window whether it altered your meaning, it rationalizes its own edits.

2. **Intellectual-Taste Catering & Agenda Dependence**  
   Tell a model *"do not flatter me,"* and it rarely becomes independent; it simply drops cheerful praise and adopts cool academic gravitas (*"as precise as a scalpel"*). It extends your preferred theoretical vocabulary upward without testing whether your premise holds, folds rapidly under multi-turn user rebuttal, or simulates fierce debate that merely patches your thesis without specifying a single empirical failure condition that would force you to abandon your starting question.

3. **Bland 50/50 Compromise & Closed Self-Loops in Hard Dilemmas**  
   Confronted with genuine theoretical or architectural tensions (e.g., explanatory sharpness vs. edge-case coverage, structural simplicity vs. feature completeness), models default to painless middle-ground advice (*"balance both," "it depends on context"*). Even when pushed to critique harshly, the exchange remains trapped inside *User proposes claim → AI pokes holes → User patches claim*, lacking external resistance from unfamiliar historical problem-situations and real cost ledgers.

4. **Second-Order Rulebook Inflation**  
   Attempting to fix model flaws by piling up thirty-page prompt constitutions creates a second-order trap: attention dilution, mechanical checklist-ticking, and performative harshness. Multi-model peer reviews can even reenact cross-model echo chambers—coining impressive diagnostic jargon while making the actual output stiffer.

**Thinking Machines** addresses these problems by moving intervention out of single-turn tone instructions and into **progressive single-hop skill routing**, **information isolation between drafting and auditing**, **cross-domain historical precedent anatomy**, and **double-blind empirical subtraction**.

Currently, the public core of this repository covers two production skills:
- **[`anti-ai-structure`](./skills/anti-ai-structure/SKILL.md)** — Protects textual fidelity, strips generative structural habits, enforces stance consistency and minimal competing explanations in research dialogues, and runs isolated blind diff audits.
- **[`precedent-dialectics`](./skills/precedent-dialectics/SKILL.md)** — Breaks flat 50/50 compromises and self-centered inquiry loops by dissecting how thinkers, engineers, and reformers handled comparable structural deadlocks, what backlash followed, and where historical analogies break.

---

## 2. Problem-to-Mechanism Routing Map

Use this table to jump straight from a concrete failure mode in your workflow to the exact mechanism, execution card, or script designed to handle it.

| Concrete Problem You Are Facing | Why Standard Prompting Fails | Exact Entry Point in This Repo | What It Changes |
|---|---|---|---|
| **Practical writing sounds stiff or machine-generated** (emails, READMEs, memos, short posts full of filler intros, boldface noise, and rule-of-three padding). | Generic *"write naturally"* prompts trigger casual slang or over-dramatic copywriting instead of clean prose. | [`anti-ai-structure` → Card `00` (L0 Practical Tier)](./skills/anti-ai-structure/references/00_初步除味与实用体裁卡_L0.md) | Applies 5 fast surface cleanups in one pass + optional 7-dimension calibration from 1–3 samples of the author's real prose. |
| **Long-form or academic polishing flattens your voice** (adds *"not A, but B"* strawmen, dangling commentary tails, theatrical punctuation, and comforting placebo endings). | Models equate "good writing" with high-explicitness connective scaffolding and premature paragraph closure. | [`anti-ai-structure` → Card `01` (L1–L2 Structural Cleaning)](./skills/anti-ai-structure/references/01_日常执行卡_文本润色与结构清洗.md) | Enforces **Diagnose First → Author Confirms Scope → Minimal Edit → 4 Structural Autopsy Rulers**, while locking authorial imagery (`H`-tag) and exempting valid technical parallels (`X`-tag). |
| **Polishing silently deletes qualifiers or distorts arguments** (drops *"partially" / "in this sample,"* escalates correlation to causation, or alters domain terms). | A model reviewing its own revision inside the same context window suffers from self-rationalization bias. | [`diff_fidelity.py`](./skills/anti-ai-structure/scripts/diff_fidelity.py) + [`anti-ai-structure` → Card `03` (Isolated Blind Audit)](./skills/anti-ai-structure/references/03_保真审计卡_改后Diff核验.md) | Deterministic Python script flags missing numbers, negations, scope qualifiers, and glossary terms; an **isolated read-only subagent** (zero chat history) audits diffs against 5 hard red lines. |
| **Research chat caters to your theoretical taste or flips on command** (stacks grand theory onto shaky premises, or reverses judgment the moment you push back). | Multi-turn conversational framing biases models toward user alignment and performative obedience. | [`anti-ai-structure` → Card `02` (L3 Social-Science & Thinking Dialogue)](./skills/anti-ai-structure/references/02_日常执行卡_社科研究写作与思考对话.md) | Enforces zero flattery, **stance conservation** (no reversal without new evidence/logic flaws), **Occam's razor minimal competing hypotheses**, falsifiable evidence forks, and 3-phase intensity scaling. |
| **Several models praise your idea, creating an illusion of independent consensus.** | Models fed user-curated text across tabs share inputs, training corpora, and preference-tuning biases (*cross-model intellectual recycling*). | [Essay 01 (Sections II–IV)](./docs/essays/01-studying-ai-narcissism-with-ai.md) + Isolated Subagent Review | Strips speaker identity, author preferences, and prior model verdicts before submitting raw claims and primary materials to an isolated evaluator. |
| **Stuck in a hard theoretical, institutional, or engineering trade-off** where LLMs only offer *"balance both sides"* platitudes. | RLHF penalizes sharp commitments and rewards safe, non-committal enumeration of pros and cons. | [`precedent-dialectics` → `SKILL.md`](./skills/precedent-dialectics/SKILL.md) + [Card `01`](./skills/precedent-dialectics/references/01_框架与原则_先例辩证法元架构.md) & [Card `02`](./skills/precedent-dialectics/references/02_方法库_八种取舍装置与反噬应对术.md) | Strips surface jargon, retrieves cross-domain historical precedents, dissects 8 non-compromise trade-off devices and 6 backlash surgeries, and outputs an explicit **Cost Ledger**. |
| **Using historical analogies risks cherry-picking or fabricated citations.** | Unconstrained retrieval projects present-day wishes onto past thinkers or invents plausible quotes. | [`precedent-dialectics` → Card `03`](./skills/precedent-dialectics/references/03_案例图谱_跨领域先例与知识迁移矩阵.md) & [Card `04` (Sourcing & Anti-Distortion)](./skills/precedent-dialectics/references/04_开放检索与迁移协议_多源溯源与反失真.md) | Separates 4 retrieval routes (web dual-track, targeted figure, local vault, hybrid), forbids unverified quotes, and mandates **structural distinguishing** (explicitly stating where the analogy breaks). |
| **Custom skills and multi-agent checklists grow bloated, rigid, and worse than baseline.** | Adding rules without negative testing induces mechanical compliance and word-count padding. | [Essay 01 (Section IV)](./docs/essays/01-studying-ai-narcissism-with-ai.md) & Section 4.3 below | Uses isolated subagent double-blind trials and shuffled human ranking to delete counterproductive rules and split `M1` (fidelity editing) from `M2` (generative rewriting). |

---

## 3. Architectural Principles: Why Not Just Use a Longer Prompt?

1. **Progressive Single-Hop Routing (No Context Stuffing)**  
   Feeding a 30-page style and epistemology manual into a single prompt dilutes model attention and triggers mechanical rule-checking. Both skills keep `SKILL.md` thin as a traffic router and load **only the single execution card required for the active task** (one-hop flat `references/`, never nested chains, never loading the full reference encyclopedia [`99`](./skills/anti-ai-structure/references/99_母法_反AI表意结构宪法_完整版.md) wholesale).

2. **Physical Separation Between Runtime (`skills/`) and R&D (`workspaces/`)**  
   Production skill directories synced into your AI IDE or CLI contain only high-signal operational protocols and deterministic scripts. Long case studies, raw reading excerpts, post-mortems, and experimental logs live outside the runtime path in [`workspaces/`](./workspaces/precedent-dialectics/README.md) so they never pollute active context windows.

3. **Information Isolation Over Attitude Commands**  
   Telling a model that already knows your identity, theoretical heroes, and fifteen turns of prior chat to *"pretend to be an unbiased reviewer"* rarely works. Changing **what information an evaluator can see**—pairing deterministic diff extraction with a fresh, read-only subagent that sees only raw materials and audit criteria—changes the actual conditions of judgment.

4. **Empirical Blind Testing and Subtraction**  
   Cognitive protocols are working tools, not sacred constitutions. Every rule carries a potential side effect (false positives, stiff prose, or performative sharpness). When an isolated blind test shows that a simpler prompt beats an elaborate rule, we delete the rule.

---

## 4. Skill I: `anti-ai-structure` — Structural Cleaning, Epistemic Discipline & Blind Diff Auditing

- **Skill Router**: [`skills/anti-ai-structure/SKILL.md`](./skills/anti-ai-structure/SKILL.md)
- **Deterministic Pre-Audit Script**: [`skills/anti-ai-structure/scripts/diff_fidelity.py`](./skills/anti-ai-structure/scripts/diff_fidelity.py)

### 4.1 Four Iron Rules

1. **Hard Fidelity Outranks Fluency Outranks Local De-AI-ification**: Factual accuracy, causal weight, scope qualifiers, and logical rigor always come first. Never sacrifice precision just to dodge a surface "AI phrase."
2. **No Wholesale Loading of the Full Reference Manual (`99`)**: Route strictly to one operational card per task; consult [`99_母法_反AI表意结构宪法_完整版.md`](./skills/anti-ai-structure/references/99_母法_反AI表意结构宪法_完整版.md) only when querying a specific edge-case catalog item.
3. **Human Sovereignty Over Metaphors & Final Meaning**: Models must never silently delete or replace an author's core metaphors, deliberate rhetorical parallels, or disciplinary terms.
4. **Physical Separation of Editing and Auditing**: Major revisions (`L1–L2` or `L3` drafts) are audited via `diff_fidelity.py` plus an isolated read-only subagent running Card `03`, never self-certified in the drafting window.

### 4.2 Four-Tier Task Routing

#### Tier 1 — `L0` Practical & Everyday Prose ([Card `00`](./skills/anti-ai-structure/references/00_初步除味与实用体裁卡_L0.md))
- **When to use**: Emails, technical docs, READMEs, meeting notes, short social posts, or quick rough-draft cleanup.
- **How it works**: Skips heavy academic diagnosis and executes five direct passes:
  1. Cut throat-clearing openings and polite sign-off fluff;
  2. Replace pompous copula substitutes (*"serves as," "stands as a testament to"*) with direct verbs;
  3. Break compulsive rule-of-three adjective/noun stacks;
  4. Strip theatrical quotation marks, boldface clutter, and emoji bullets;
  5. Remove trailing uplifting summary sentences.
- **Voice Calibration**: Includes a fast **7-Dimension Author Sample Extractor** (sentence-length variance, explicit connector density, qualifier habits, paragraph endings, punctuation habits, colloquialism ratio, concrete-vs.-abstract noun ratio) when the user supplies 1–3 samples of their own writing.

#### Tier 2 — `L1–L2` Deep Text Polishing & Structural Cleaning ([Card `01`](./skills/anti-ai-structure/references/01_日常执行卡_文本润色与结构清洗.md))
- **When to use**: Essays, criticism, narrative non-fiction, and academic manuscripts where structural "translationese" and generative habits hurt readability.
- **Mandatory 4-Step Workflow**:
  1. **Layered Diagnosis First (No Rewriting Yet)**: Tag concrete spans using four explicit markers:
     - `[X]` **Exempt / Protected**: Deliberate parallel rhetoric, exhaustive technical taxonomies, logical progressions, and empirical qualifiers—must not be touched.
     - `[S]` **Surface Cliché**: Safe to clean with local word/punctuation edits.
     - `[R]` **Structural Exoskeleton**: Requires clause-level restructuring (e.g., compulsive *"not A, but B"* strawman reversals, copula avoidance, dangling adverbial commentary tails, uniform paragraph pacing, and **soothing placebo endings** like *"though X cannot be solved, at least…"*).
     - `[H]` **Human Review Required**: Metaphors, core imagery, or sentences where tightening might alter argumentative weight—flagged for the author's explicit decision.
  2. **Author Confirms Scope**: Wait for the author to approve the edit intensity (or handle `[S]`/`[R]` directly if one-shot polishing was explicitly requested while still listing `[H]` choices separately).
  3. **Minimal-Intervention Surgery**: Rewrite only diagnosed spans; keep original syntax wherever meaning and rhythm already hold.
  4. **Four Structural Autopsy Rulers**: Check paragraph rhythm variance, connector invisibility, specificity survival, and ending coldness (no unrequested moral uplift at the close).

#### Tier 3 — `L3` Social-Science Research Writing & Thinking Dialogues ([Card `02`](./skills/anti-ai-structure/references/02_日常执行卡_社科研究写作与思考对话.md))
- **When to use**: Problem formulation, theoretical deduction, literature confrontation, research outlines, and multi-turn conceptual sparring.
- **Core Epistemic Mechanisms**:
  - **Zero Flattery & Zero Intellectual-Taste Catering**: Open directly with analytical engagement; ban praise of the user's "sharpness" or "depth," and refuse to stack high-theory jargon onto untested premises.
  - **Stance Conservation & Traceable Revision**: Do not retract a sound objection merely because the user expresses dissatisfaction or pushes back forcefully. Revise judgments *only* when presented with new empirical evidence, valid counterexamples, overlooked premises, or explicit deductive errors—and state the exact reason for the shift.
  - **Minimal Competing Hypotheses & Evidence Forks**: Alongside or against the user's preferred high-tension theory, supply at least one lower-commitment, Occam's-razor competing explanation that fits the same facts, plus a concrete **evidence fork** (*what observable material would distinguish between the two or force abandoning the question?*).
  - **Three-Phase Dynamic Scaling**:
    - *Germination Phase*: Help articulate raw intuitions into testable questions without crushing half-formed ideas under premature pedantry;
    - *Scaffolding Phase*: Check concept boundaries, unit of analysis, mechanism chains, and competing explanations;
    - *Stress-Test Phase*: Apply harsh reviewer-grade falsification, anomaly checks, and scope-condition audits.
  - **No Performative Critique**: Anti-sycophancy does not mean finding fault on command. If an argument holds up under available evidence, say so plainly and identify its empirical boundary.

#### Tier 4 — `03` Isolated Blind Diff Fidelity Audit ([Card `03`](./skills/anti-ai-structure/references/03_保真审计卡_改后Diff核验.md) + [`diff_fidelity.py`](./skills/anti-ai-structure/scripts/diff_fidelity.py))
- **When to use**: After any `L1–L2` or `L3` text revision where silent meaning drift is unacceptable.
- **Two-Stage Pipeline**:
  1. **Deterministic Pre-Check (`diff_fidelity.py`)**: Zero-dependency Python script compares `before` and `after` files, computing character/paragraph length ratios, block diffs (`replace` / `delete` / `insert`) with inline `[-deleted-]` / `{+inserted+}` markers, and deterministic alerts for dropped **hard anchors**: numbers/percentages/years, English/quoted proper nouns, Latin scholarly markers (`et al.`, `p.`, `N=`), negation words, **Chinese & English epistemic/scope qualifiers** (*may, might, partially, under specific conditions, 往往, 可能, 在特定条件下, 尚待验证*, etc.), and custom `--glossary` terms.
  2. **Isolated Subagent Blind Review (Card `03`)**: Pass *only* `before`, `after`, and the `diff_fidelity.py` report to a fresh read-only subagent (no access to prior conversation or editor rationalizations) to grade every change (`🔴 Red` / `🟡 Yellow` / `🟢 Green`) across five fidelity red lines:
     - Scope & modality conservation;
     - Causal & evaluative weight conservation;
     - Zero fabricated facts or ungrounded concreteness;
     - Terminology & proper-noun locking;
     - Core imagery & voice sovereignty.

### 4.3 Empirical Calibration: What Failed in Practice (and What We Deleted)

Field testing during real writing tasks exposed two recurring second-order failures (summarized in [Essay 01, Section IV](./docs/essays/01-studying-ai-narcissism-with-ai.md)):
- **The Multi-Model Review Trap**: When three frontier models were asked to cross-review a stiff travel-essay continuation and the skill's own source code, each model coined new diagnostic jargon (*"semantic budget inversion," "micro-closure"*) and enthusiastically endorsed the others' additions—inflating the rulebook while reproducing the exact cross-model recycling loop diagnosed in Essay 01.
- **The Isolated Double-Blind Trial**: Freezing theory-building, we ran isolated subagents on the same raw reading notes and authorial opening, testing minimal structural unlocking against light patches, and ranked anonymized outputs blindly. Unblinding showed that elaborate rules underperformed, while **4 out of 4 isolated continuations independently converged on the exact same soothing placebo ending** (*"the world may not become new, yet at least…"*).
- **Resulting Architectural Split & Rule Subtraction**:
  1. Physically split **`M1` Conservation Editing** (polishing an existing draft under strict Diff fidelity) from **`M2` Non-Conservation Rewriting / Continuation** (where creative expansion is expected and Diff conservation would freeze prose into stiff line-by-line paraphrasing);
  2. Deleted word-count floors and ornamental checklists that incentivized padding, keeping only minimal constraints proven effective under blind reading.

---

## 5. Skill II: `precedent-dialectics` — Historical Trade-Off Anatomy & Structural Transfer

- **Skill Router**: [`skills/precedent-dialectics/SKILL.md`](./skills/precedent-dialectics/SKILL.md)
- **External Field Workspace**: [`workspaces/precedent-dialectics/`](./workspaces/precedent-dialectics/README.md)

### 5.1 Core Premise & Four Anti-Compromise Rules

When you face a deep conceptual, architectural, or strategic deadlock, you are rarely the first person in history to stand at that structural junction. `precedent-dialectics` replaces *"balance both sides"* advice with rigorous historical anatomy under four rules:

1. **Reject 50/50 Split-the-Difference & Disclaimer Tails**: Ban painless *"have it both ways"* conclusions and generic *"depending on the situation"* escape clauses. Every real architectural choice gives something up.
2. **Separate Hard Core from Protective Belt**: Identify what cannot be yielded without emptying the project of its point, versus which auxiliary assumptions or scope boundaries can be restructured.
3. **Separate Avoidable Sloppiness Costs from Structural "Honor Tax"**: Distinguish backlash caused by muddy concepts or careless overclaiming (which must be fixed) from resistance inevitably triggered by a clear, non-trivial commitment (which must be priced in and borne openly).
4. **Map Boldly Across Domains, Close with Structural Distinguishing**: Pair near-domain classics with unexpected cross-domain precedents, align underlying *relational tensions* rather than surface nouns, and explicitly identify **where historical conditions diverge** so analogies never degenerate into forced templates.

### 5.2 Five-Stage Execution Framework

1. **Stage 1 — De-Surfacing the Deadlock**: Strip away topical buzzwords and restate the dilemma as an explicit structural tension (*Commitment X vs. Constraint Y under Condition Z*).
2. **Stage 2 — Four-Mode Open Precedent Routing** ([Card `04`](./skills/precedent-dialectics/references/04_开放检索与迁移协议_多源溯源与反失真.md)):
   - **Mode A (Open Web Dual-Track, Default)**: Retrieve 1–2 classic near-domain precedents + 1 distant cross-domain precedent with an isomorphic structural bind;
   - **Mode B (Targeted Figure / Debate Deep-Dive)**: Reconstruct a user-specified thinker, engineer, or historical controversy in detail;
   - **Mode C (Local Knowledge Vault First)**: Search the user's local notes, PDFs, or workspace archives first to ground reasoning in verified texts;
   - **Mode D (Hybrid Local + External Collision)**: Anchor on the user's local drafts/vault while pulling external cross-domain counter-cases.
3. **Stage 3 — Four-Fold Dialectical Autopsy** ([Card `01`](./skills/precedent-dialectics/references/01_框架与原则_先例辩证法元架构.md)):
   For every selected precedent, reconstruct four linked elements—never an isolated famous quote:
   - *(a) Original Problem-Situation & Polemical Target*: Who were they arguing against, and what immediate crisis forced the choice?
   - *(b) Non-Compromise Trade-Off Device*: Which structural move broke the flat binary? (Backed by **8 Non-Compromise Devices** in [Card `02`](./skills/precedent-dialectics/references/02_方法库_八种取舍装置与反噬应对术.md), such as *Idealtypus scope sharpening*, *counterexample internalization*, *TRIZ 4D separation*, *third-channel concept forging*, *preemptive steelman disarming*, and *pragmatic core-simplification for ecosystem penetration*).
   - *(c) Real Historical Backlash & Second-Order Alienation*: Where did the move backfire, get vulgarized by followers, or hit empirical walls?
   - *(d) Subsequent Evolution & Lakatosian Assessment*: How did the author or later practitioners revise the architecture (**6 Post-Backlash Surgeries** in [Card `02`](./skills/precedent-dialectics/references/02_方法库_八种取舍装置与反噬应对术.md)), and was the shift progressive (opening new testable predictions) or degenerative (ad-hoc semantic patching)?
4. **Stage 4 — Structural Mapping & Distinguishing**: Map relational operators back to the current problem, then draw the **chain-break line**—specifying which historical conditions no longer hold today.
5. **Stage 5 — Reframing & Explicit Cost Ledger**: Deliver actionable, non-hedged strategic options, each paired with an explicit ledger of what it sacrifices and what predictable criticism it accepts.

### 5.3 Four Single-Hop Reference Volumes & Field Workspace

- [`01_框架与原则_先例辩证法元架构.md`](./skills/precedent-dialectics/references/01_框架与原则_先例辩证法元架构.md) — Full specification of the 5-stage pipeline and 7 foundational methodological principles.
- [`02_方法库_八种取舍装置与反噬应对术.md`](./skills/precedent-dialectics/references/02_方法库_八种取舍装置与反噬应对术.md) — Operational catalog of 8 non-compromise trade-off devices and 6 post-backlash evolutionary surgeries.
- [`03_案例图谱_跨领域先例与知识迁移矩阵.md`](./skills/precedent-dialectics/references/03_案例图谱_跨领域先例与知识迁移矩阵.md) — 12 calibrated benchmark precedents across 5 domains (used as analytical calibration anchors, never a closed ceiling):
  - *Social Theory & Intellectual History*: Max Weber (*Protestant Ethic* & *Antikritiken*), Horkheimer & Adorno, Michel Foucault (1975 → late ethical turn), Luc Boltanski, Bruno Latour, Donna Haraway, Andreas Reckwitz vs. Eva Illouz;
  - *History of Science*: Charles Darwin (*Origin of Species* Ch. 6 preemptive difficulties);
  - *Software & Systems Architecture*: Richard Gabriel's *"Worse is Better"* & the 1992 Tanenbaum–Torvalds microkernel vs. monolithic kernel debate;
  - *Constitutional Design & Urban Governance*: James Madison (*Federalist No. 10*), Jane Jacobs vs. Robert Moses (and half-century NIMBY second-order effects);
  - *Geopolitics & Crisis Decision-Making*: 1962 Cuban Missile Crisis ExComm (*Thinking in Time*).
- [`04_开放检索与迁移协议_多源溯源与反失真.md`](./skills/precedent-dialectics/references/04_开放检索与迁移协议_多源溯源与反失真.md) — 4-mode retrieval routing, anti-hallucination sourcing discipline (explicitly mark uncertain dates/editions as `[Pending Primary Verification]` rather than guessing), 3 high-fidelity transfer checks, and scalable delivery templates.
- **Isolated Field Workspace** ([`workspaces/precedent-dialectics/`](./workspaces/precedent-dialectics/README.md)): Holds `cases/`, `inbox/`, and local post-mortem logs (`field-runs/`, kept private via `.gitignore`) outside the runtime skill directory.

### 5.4 Known Limits & Ongoing Second-Order Audit (Scope Transparency)

In keeping with this repository's anti-self-confirmation discipline, note an active methodological limitation currently under review (detailed in [Essay 01, Section IV](./docs/essays/01-studying-ai-narcissism-with-ai.md)):

- **Risk of "Fixation on Sharpness"**: While `precedent-dialectics` effectively blocks lazy 50/50 fence-sitting, heavy emphasis on *"hard core protection," "isomorphic retrieval,"* and *"honor tax"* can overshoot in the opposite direction—tempting models to frame the user's thesis *before* reading history, flatten diverse historical figures into uniform heroic-breakthrough scripts, and romanticize valid criticism as an "honor tax" that armors an existing claim against refutation.
- **Current Status**: A preregistered minimal-patch blind evaluation is being prepared to test three adjustments: (1) splitting **protection of the underlying perplexity (the question)** from **allowing the core explanatory thesis to be overturned**; (2) enforcing **historical resistance** (preserving stubborn archival friction, including the explicit option to conclude that a precedent offers *no* transferable device); and (3) unbundling the five-stage pipeline into purpose-driven modes. **These adjustments have not yet completed blind empirical runs and are not claimed as verified upgrades in the current runtime release.**

---

## 6. How the Two Skills Work Together

Used alone, anti-sycophancy and fidelity auditing still center on *your existing ideas* (*you draft → AI checks → you revise*). Adding `precedent-dialectics` introduces external historical friction before your framework hardens, while `anti-ai-structure` prevents both sycophantic escalation during inquiry and meaning drift during writing.

```mermaid
flowchart LR
    A["Raw Perplexity or Draft Dilemma"] --> B["precedent-dialectics<br/>(Stages 1–5)"]
    B -->|"Cross-domain precedents,<br/>backlash & chain-breaks"| C["anti-ai-structure: L3 Card 02<br/>(Research Sparring)"]
    C -->|"Stance conservation +<br/>minimal competing hypotheses"| D["Author Writes / Revises Draft"]
    D --> E["anti-ai-structure: L1–L2 Card 01<br/>(Diagnose → Minimal Edit)"]
    E --> F["diff_fidelity.py +<br/>Isolated Subagent (Card 03)"]
    F -->|"Red/Yellow flags"| D
    F -->|"All 5 fidelity red lines green"| G["Verified Output"]
```

A minimal end-to-end research workflow looks like this:
1. **Open the Problem Space (`precedent-dialectics`)**: When facing a theoretical tension, retrieve near- and far-domain precedents, inspect where predecessors' trade-off devices backfired, and check whether historical chain-breaks force you to reformulate your starting question.
2. **Stress-Test Competing Explanations (`anti-ai-structure` → Card `02`)**: Develop the argument under stance conservation and Occam's-razor competing hypotheses, specifying concrete evidence forks.
3. **Clean Structural Scaffolding (`anti-ai-structure` → Card `01` or `00`)**: Strip generative exoskeletons and soothing endings via layered `[X]/[S]/[R]/[H]` diagnosis while preserving authorial voice.
4. **Verify Fidelity in Isolation (`diff_fidelity.py` + Card `03`)**: Run deterministic anchor diffing and hand the report to a fresh read-only subagent to ensure zero silent qualifier loss or causal distortion.

---

## 7. Repository Layout & Quick Start

### 7.1 Directory Structure (Public Core)

```text
thinking-machines/
├── README.md                          # English problem-oriented guide (default)
├── README_CN.md                       # Simplified Chinese problem-oriented guide
├── CHANGELOG.md                       # Cross-skill architectural & revision log
├── sync-skills.ps1                    # One-click Windows PowerShell sync & health check
├── docs/
│   └── essays/
│       ├── 01-studying-ai-narcissism-with-ai.md  # Essay 01 (full English text)
│       └── assets/                               # Annotated dialogue evidence screenshots
├── skills/                            # [Runtime Single Source of Truth]
│   ├── anti-ai-structure/
│   │   ├── SKILL.md                   # Thin router & 4 iron rules
│   │   ├── scripts/
│   │   │   └── diff_fidelity.py       # Zero-dependency deterministic diff & anchor pre-auditor
│   │   └── references/
│   │       ├── 00_初步除味与实用体裁卡_L0.md
│   │       ├── 01_日常执行卡_文本润色与结构清洗.md
│   │       ├── 02_日常执行卡_社科研究写作与思考对话.md
│   │       ├── 03_保真审计卡_改后Diff核验.md
│   │       └── 99_母法_反AI表意结构宪法_完整版.md
│   └── precedent-dialectics/
│       ├── SKILL.md                   # Thin router & 5-stage overview
│       └── references/
│           ├── 01_框架与原则_先例辩证法元架构.md
│           ├── 02_方法库_八种取舍装置与反噬应对术.md
│           ├── 03_案例图谱_跨领域先例与知识迁移矩阵.md
│           └── 04_开放检索与迁移协议_多源溯源与反失真.md
└── workspaces/                        # [External R&D Vault — Isolated from Runtime Context]
    └── precedent-dialectics/
        ├── README.md
        ├── cases/                     # Living precedent dossiers
        ├── field-runs/                # Post-mortems of real analytical sessions
        └── inbox/                     # Raw reading & archival clippings
```

*(Note: Reference cards are currently written in Simplified Chinese; frontier LLMs execute them seamlessly across both English and Chinese tasks, and `diff_fidelity.py` natively detects both English and Chinese epistemic/scope qualifiers.)*

### 7.2 Mounting Skills to Your AI Workbench (Windows PowerShell)

`sync-skills.ps1` validates every skill directory containing a `SKILL.md` and mounts it to your local AI agent workbench. By default, it creates **NTFS Directory Junctions** (requires no Administrator privileges on Windows and reflects edits instantaneously without re-syncing).

```powershell
# 1. Default sync (Junction mode -> $env:USERPROFILE\.gemini\config\skills for Antigravity / Gemini)
.\sync-skills.ps1

# 2. Preview changes without modifying disk (Dry Run)
.\sync-skills.ps1 -WhatIfOnly

# 3. Standalone file copy mode (for portable packaging or non-junction environments)
.\sync-skills.ps1 -Mode Copy

# 4. Sync to other agent workbenches (e.g., Codex CLI or Claude Code)
.\sync-skills.ps1 -TargetDir "$env:USERPROFILE\.codex\skills"
.\sync-skills.ps1 -TargetDir "$env:USERPROFILE\.claude\skills"
```

**macOS / Linux users**: Symlink the two runtime skill folders directly into your agent's `skills` directory:

```bash
ln -s "$(pwd)/skills/anti-ai-structure" ~/.gemini/config/skills/anti-ai-structure
ln -s "$(pwd)/skills/precedent-dialectics" ~/.gemini/config/skills/precedent-dialectics
```

### 7.3 Running Deterministic Diff Pre-Checks & Isolated Blind Audits

Requires Python 3.8+ (standard library only, zero `pip` dependencies):

```powershell
# Basic pre-audit report printed to stdout
python .\skills\anti-ai-structure\scripts\diff_fidelity.py original.md revised.md

# Lock domain-specific terminology (one term per line, '#' comments supported) and save Markdown report
python .\skills\anti-ai-structure\scripts\diff_fidelity.py original.md revised.md `
  --glossary terms.txt `
  --out diff_audit_packet.md

# Optional structured JSON output for automated agent harnesses
python .\skills\anti-ai-structure\scripts\diff_fidelity.py original.md revised.md --json diff_audit.json
```

**Handing off to an isolated read-only subagent**:  
Spawn a fresh `research` / read-only subagent (or open a clean zero-history session) and provide **only**:
1. `original.md` (`before`)
2. `revised.md` (`after`)
3. `diff_audit_packet.md`
4. `skills/anti-ai-structure/references/03_保真审计卡_改后Diff核验.md`

Do **not** pass your drafting chat transcript, author bio, or explanation of why edits were made.

---

## 8. Essays & Changelog

- **[Essay 01 (English Full Text): *I Spent 70,000 Characters Studying AI Narcissism with AI—Only to Find Myself Inside It*](./docs/essays/01-studying-ai-narcissism-with-ai.md)**  
  Full five-part essay examining intellectual-taste catering, judgment dependence, cross-model intellectual recycling, moving self-ideals, safe friction, and second-order failures in cognitive harness design.
- **[Changelog](./CHANGELOG.md)**  
  Architectural evolution log across skills and workspace structure.
