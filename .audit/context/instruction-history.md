# Instruction History (distilled, secret-free)

This file summarizes user intent per session so future audits can work without
raw transcripts. Safe to commit. Contains no secrets, keys, or credentials.

## Session 2026-07-25 (03549eb0) — Auditor plugin setup

**User:** akhtar@crashfreeindia.org

**What was asked:**
1. Unzip an uploaded "auditor-plugin" archive and read its README to understand
   its structure (auditor subagent, audit skill, hooks, scripts).
2. Install it globally (user level, ~/.claude) so it is available in ALL
   projects: the `auditor` subagent, the `audit` skill, and two hooks
   (SessionEnd + PreCompact from hooks/hooks.json). If any piece can't install
   cleanly at global level, fall back to project level and say which.
3. Ensure raw session transcripts are never committed — `.audit/sessions/` must
   be git-ignored; confirm the `.gitignore`.
4. Run `scripts/backfill-sessions.js` to import local Claude Code sessions
   (web-app sessions are not found; zero is an acceptable result).
5. Run a first full audit of THIS project (use `/auditor:audit` if active, else
   follow skills/audit/SKILL.md directly).
6. Report back in plain language: what was installed and where, whether the
   self-archive hook is active (verify a transcript appears in .audit/sessions/),
   and the audit score + Critical/Moderate/Low counts + report paths.
   Explicit constraint: **do not fix anything found; report only.** Ask before
   file changes if desired.

**What the builder did (from transcript):**
- Read plugin README, plugin.json, hooks.json, agent, skill, rubric, schema,
  scripts (archive-session.js, backfill-sessions.js, setup-cron.md).
- Spawned a subagent to confirm current Claude Code global-install conventions
  (user-level agents in ~/.claude/agents/, skills in ~/.claude/skills/).
- Inspected launcher-settings.json (existing SessionStart + Stop hooks) and
  decided to add the two new hooks via ~/.claude/settings.json with an ABSOLUTE
  script path, because ${CLAUDE_PLUGIN_ROOT} does not resolve outside a plugin;
  relied on Claude Code merging hooks across settings sources.
- Installed the agent + skill to user level, kept a permanent plugin home for
  the scripts, and wrote ~/.claude/settings.json.
- Transcript ends at the settings.json write; steps 5 (audit) and 6 (plain
  summary) were not completed within the captured transcript.

**Builder assumptions worth remembering:**
- Treated this near-empty repo as the audit target (it has no code), so a "full
  audit" here yields only hygiene findings.
- `.audit/.gitignore` = single line `sessions/` deemed sufficient (verified
  correct: transcript is ignored, reports remain committable).

**Recurring user patterns to watch (for increasingly personal future audits):**
- Tends to say "confirm/make sure X is correct" without asking for the proof
  command output.
- Bundles tooling-install and first-real-use into one prompt.
- Strong, clear guardrails when he cares (explicit "do NOT fix, report only";
  explicit "ask before changes") — honor these strictly.
- Does not yet keep a CLAUDE.md; adding one would raise audit confidence.
