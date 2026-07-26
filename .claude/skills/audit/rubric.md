# Audit Rubric v1.0 (fixed — do not improvise)

## Severity definitions

**CRITICAL** — Any of: exploitable security flaw (exposed secret, missing auth on a
route, RLS disabled on user data, SQL/prompt injection path); data loss or corruption
possible in normal use; money/statutory-compliance calculation errors; an irreversible
automated action with no human gate; the system does the OPPOSITE of an explicit user
instruction.

**MODERATE** — Any of: bug reachable through realistic (not exotic) usage; missing
error/edge handling on a primary flow; significant instruction drift (built something
meaningfully different from what was asked, but not harmfully); dependency with a known
high-severity vulnerability but no clear exploit path here; missing validation that
currently survives only by luck; meaningful redundancy (duplicate logic that WILL
diverge).

**LOW** — Code smell, dead code, minor redundancy, missing nice-to-have states, naming/
consistency issues, low-severity dependency advisories, unimplemented "would be nice"
user remarks, documentation gaps.

When torn between two severities, choose the higher one and set finding confidence to
"medium" — under-alarming a non-developer owner is worse than over-alarming.

## Buckets (orthogonal to severity — every finding gets exactly one)

`security` | `correctness` | `data-integrity` | `instruction-fidelity` |
`maintainability` | `redundancy` | `edge-cases` | `agentic-safety`

## Score

Start at 100. Deduct: **Critical −15**, **Moderate −5**, **Low −1**. Floor at 0.
If `context_confidence` is "low", cap the maximum reportable score at 85 (you cannot
certify instruction fidelity you could not check) and say so in the report.

Grades: **A ≥ 90** (ship-ready pending human spot-check) · **B 75–89** (fix Moderates
before real users) · **C 60–74** (structured fix session needed) · **D < 60** (do not
use with real data/money until Criticals resolved).

Show the arithmetic in every report. Scores are comparable across runs ONLY because
this rubric never changes; if the rubric is ever revised, bump the version and note it
in reports.
