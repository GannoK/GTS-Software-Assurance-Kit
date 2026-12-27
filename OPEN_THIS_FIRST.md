# OPEN THIS FIRST - GTS Software Assurance Kit v1.3.0

**No programming experience is required to begin.**

This kit helps you use an AI assistant as a structured software-building partner without treating the AI as an unquestionable authority.

## The 10-minute path

1. Open `00_QUICK_START/QUICK_START_ONE_PAGE.pdf`.
2. Read `01_BEGINNER_GUIDE/02_FIVE_MINUTE_SETUP.md`.
3. Read `01_BEGINNER_GUIDE/06_CHOOSE_YOUR_ASSURANCE_PROFILE.md`.
4. Copy `02_PROJECT_KNOWLEDGE_TEMPLATE` into your software project and rename the copy `PROJECT_KNOWLEDGE`.
5. Fill in what you know. Write `UNKNOWN` when you do not know.
6. Give the AI `03_PROMPTS/01_START_A_NEW_PROJECT.txt`.
7. Build only the first small implementation slice.
8. Verify the result before continuing.
9. Update project state/tests with evidence.
10. Create a handoff before a long session ends.

## If you use ChatGPT

Follow `10_CHATGPT_SETUP/00_READ_ME_FIRST.md`.

## If you want a printable tutorial

Open `11_HANDBOOK/Secure_AI_Software_Starter_Handbook_v1.1.pdf`. The file name is the historical v1.1 title and is kept as published.

## The core rule

**AI output is a proposal until evidence proves the relevant result.**

For consequential work, require:
- exact scope;
- assumptions;
- security impact;
- rollback/recovery;
- verification;
- explicit approval for destructive/production/high-privilege actions.

## Choose a profile

- STARTER - local learning/prototype.
- PRODUCTION - real users, internet exposure, or meaningful real data.
- HIGH ASSURANCE - high-impact systems where failure can cause severe harm.

## Where this comes from

This kit is the operational, beginner-usable layer of **PSI-Foundation / PSI-Architecture v0.1.1**, the architecture framework behind Guild Technology Solutions. The PSI side defines the contracts; this repository is one implementation that honours them on a real project.

Where each piece is written down:

| This kit | PSI contract it answers to |
| --- | --- |
| STARTER / PRODUCTION / HIGH ASSURANCE profiles | `gts.psi.blast_yield_classifier/v1.0` (SEC-BOUND-0010, `PSI-RES-OPS-0001`) |
| Control families in `security/security_profile.yaml` | `gts.psi.governed_harness_protocol/v1.0` (SEC-BOUND-0001, SEC-BOUND-0002, SEC-BOUND-0005) |
| License and dependency boundaries | `gts.psi.module_independence/v1.0` (`ADR-IP-0001`, SEC-BOUND-0001) |
| Execution containment rules | `ADR-SEC-0000` |
| External standards mapping | `09_REFERENCE/05_STANDARDS_CROSSWALK.md` |

If the kit saves you time, you can support the work at <https://github.com/sponsors/GannoK>.

## Public distribution

This package is released as part of the **GTS Software Assurance Kit** repository under a single open license, **Apache-2.0**, covering code, schemas, workflows, JSON templates, documentation, guides, prompts, and handbooks alike (see `REUSE.toml`, `LICENSE`, `LICENSE_DECISION.md`, `NOTICE`, `ATTRIBUTION.md`, and `PUBLIC_RELEASE_READINESS.md`).
