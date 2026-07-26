#!/usr/bin/env node
/**
 * One-time backfill: copies EXISTING Claude Code CLI transcripts for the current
 * project from ~/.claude/projects/<encoded-project-path>/ into ./.audit/sessions/.
 *
 * Run from the project root:   node <plugin-path>/scripts/backfill-sessions.js
 * Or just ask Claude Code:     "run the auditor backfill script for this project"
 *
 * Notes:
 * - Covers CLI sessions (stored locally as JSONL). Claude Code on the web keeps
 *   its own history and is not on local disk; export those manually if needed.
 * - Encoding rule: project path with non-alphanumeric chars replaced by "-"
 *   (e.g. C:\Users\me\proj -> C--Users-me-proj). If the exact folder isn't found,
 *   the script lists candidates so you can pick.
 */
const fs = require("fs");
const path = require("path");
const os = require("os");

const projectDir = process.cwd();
const claudeProjects = path.join(os.homedir(), ".claude", "projects");

if (!fs.existsSync(claudeProjects)) {
  console.error("No ~/.claude/projects directory found. Nothing to backfill.");
  process.exit(1);
}

const encoded = projectDir.replace(/[^A-Za-z0-9]/g, "-");
let sourceDir = path.join(claudeProjects, encoded);

if (!fs.existsSync(sourceDir)) {
  const candidates = fs.readdirSync(claudeProjects).filter(d => {
    const tail = projectDir.split(/[\\/]/).filter(Boolean).pop() || "";
    return tail && d.toLowerCase().includes(tail.toLowerCase());
  });
  if (candidates.length === 1) {
    sourceDir = path.join(claudeProjects, candidates[0]);
    console.log(`Exact match not found; using close match: ${candidates[0]}`);
  } else {
    console.error(`Could not find transcripts for ${projectDir}`);
    console.error(`Looked for: ${encoded}`);
    if (candidates.length) console.error(`Candidates:\n  ${candidates.join("\n  ")}`);
    console.error(`All project folders live in: ${claudeProjects}`);
    process.exit(1);
  }
}

// Transcripts may sit directly in the folder or under a sessions/ subdir depending on version.
const collect = dir =>
  fs.existsSync(dir)
    ? fs.readdirSync(dir).filter(f => f.endsWith(".jsonl")).map(f => path.join(dir, f))
    : [];
const files = [...collect(sourceDir), ...collect(path.join(sourceDir, "sessions"))];

if (!files.length) {
  console.error(`Found the project folder but no .jsonl transcripts inside: ${sourceDir}`);
  process.exit(1);
}

const destDir = path.join(projectDir, ".audit", "sessions");
fs.mkdirSync(destDir, { recursive: true });
const gi = path.join(projectDir, ".audit", ".gitignore");
if (!fs.existsSync(gi)) fs.writeFileSync(gi, "sessions/\n");

let copied = 0;
for (const src of files) {
  const stat = fs.statSync(src);
  const stamp = stat.mtime.toISOString().slice(0, 10);
  const dest = path.join(destDir, `${stamp}-${path.basename(src).slice(0, 8)}.jsonl`);
  if (!fs.existsSync(dest)) {
    fs.copyFileSync(src, dest);
    copied++;
  }
}
console.log(`Backfilled ${copied} of ${files.length} session transcript(s) into .audit/sessions/`);
