---
name: audit
description: Run a full independent audit of the current project — code, security, database, edge cases, redundancies, and fidelity to the user's instructions. Use when the user says "audit", "run audit", "check what was built", "quality check", or similar. Produces a scored report (Critical/Moderate/Low) plus an audit of the user's own prompts. Read-only — never fixes anything.
---

# Audit Workflow

Delegate the entire audit to the **auditor** subagent. Pass it this workflow verbatim as
its task, along with any scope the user specified (e.g. "only the backend"). Do not audit
in the main conversation context.

The auditor must execute these phases IN ORDER and must not skip the report phase even
if earlier phases partially fail.

## Phase 0 — Context reconstruction

1. Read `CLAUDE.md`, `README.md`, and any `DECISIONS.md` / `.audit/context/*.md`.
2. Read archived session transcripts in `.audit/sessions/` (newest first). These are
   JSONL; extract (a) every user instruction, (b) every builder decision/assumption,
   (c) anything the user asked for that has no corresponding implementation. If the
   format is unfamiliar, read it as plain text — you are a language model, parse
   resiliently. If `.audit/sessions/` is empty, note it and fall back to git history
   (`git log --oneline -50`, recent diffs) for intent reconstruction.
3. Record which context sources were available. This determines `context_confidence`
   in the report (high = transcripts + CLAUDE.md; medium = one of them; low = git only).

## Phase 1 — System mapping

Map what actually exists: directory tree, entry points, frontend framework, API routes,
database schema (read migration files and/or Supabase MCP `list_tables`), external
services, environment variables referenced, agents/automations, cron/scheduled jobs.
Write a one-paragraph system description — this proves you understood the system before
judging it.

## Phase 2 — Deterministic scans (run what applies, all in read-only/report mode)

- JS/TS: `npx tsc --noEmit` (if tsconfig exists), `npx eslint . --format json` (if
  configured), `npm audit --json`.
- Python: `pip-audit` / `python -m pyflakes` if available.
- Secrets: grep for likely secrets in tracked files (`api[_-]?key|secret|password|token`
  followed by assignment of a literal) — exclude `.env*` files themselves but flag if
  `.env` is committed to git (`git ls-files | grep -i env`).
- Supabase (if MCP available): `get_advisors` for security and performance advisories;
  check RLS enabled on all user-facing tables.
- Record every scanner that was unavailable under `not_verified`.

## Phase 3 — Reasoned review

Using the checklist in your agent definition (frontend, backend, database, agents,
edge cases, redundancy), review the code the scanners cannot judge: logic, edge cases,
architecture, silent failure paths. Every finding needs file:line evidence.

## Phase 4 — Instruction fidelity + instruction quality

1. Fidelity: for each significant user instruction found in Phase 0, verify the
   implementation matches. Flag drift, silent assumptions, and unimplemented requests.
2. Quality (auditing the user): list concrete instances where the user's prompt was
   ambiguous/under-specified and what the builder guessed. For each, write the improved
   prompt the user SHOULD have given. Add 1–3 standing recommendations for his prompting
   style, informed by your persistent memory of his patterns.

## Phase 5 — Score and report

1. Score strictly per `rubric.md` in this skill directory. Never improvise weights.
2. Write the report as JSON conforming to `report-schema.json` in this skill directory,
   to `.audit/reports/<YYYY-MM-DD-HHmm>.json` — EXCEPTION to read-only: the auditor may
   write ONLY inside `.audit/reports/` and `.audit/context/`. Nothing else, ever.
3. Also write a human-readable `.audit/reports/<same-stamp>.md` — findings grouped
   Critical → Moderate → Low, each with: what, where, why it matters (plain language),
   and a **ready-to-paste fix prompt for Claude Code**. End with the instruction-quality
   section and the score with its arithmetic shown.
4. Append one line to `.audit/reports/index.csv`:
   `timestamp,score,grade,critical,moderate,low,context_confidence` (create with header
   if missing). This is the audit history/trend record.
5. If the environment variable `AUDIT_DASHBOARD_URL` is set, POST the JSON report to it
   (this will later feed the cloud dashboard). If unset or the POST fails, note it and
   continue — the local report is the source of truth.

## Phase 6 — Distill context for future audits

Write/update `.audit/context/instruction-history.md`: a distilled, secret-free summary
of user intent per session (what was asked, what was assumed). This file is safe to
commit and lets cloud-based audits work without raw transcripts.

## Reporting back to the user

The main conversation should relay: score + grade, counts per bucket, top 3 findings in
plain language, top instruction-quality insight, and the paths of the two report files.
Do not dump the full report into chat.

## Periodic mode

If the user asks for recurring audits, explain that in-chat agents cannot self-schedule;
point to `scripts/setup-cron.md` in this plugin for the GitHub Actions recipe that runs
`claude -p "/auditor:audit"` on a schedule.
