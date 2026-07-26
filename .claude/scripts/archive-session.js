#!/usr/bin/env node
/**
 * SessionEnd hook: archives the just-ended session transcript into the project
 * at .audit/sessions/<YYYY-MM-DD>-<sessionid8>.jsonl so the auditor can
 * reconstruct instruction history without hunting through ~/.claude.
 *
 * Receives hook input JSON on stdin: { session_id, transcript_path, cwd, ... }
 * Always exits 0 — an archiving failure must never block or annoy a session.
 */
const fs = require("fs");
const path = require("path");

function main(raw) {
  let input = {};
  try { input = JSON.parse(raw || "{}"); } catch (_) { /* tolerate */ }

  const transcript = input.transcript_path;
  const cwd = input.cwd || process.cwd();
  const sessionId = (input.session_id || "unknown").slice(0, 8);

  if (!transcript || !fs.existsSync(transcript)) process.exit(0);

  try {
    const destDir = path.join(cwd, ".audit", "sessions");
    fs.mkdirSync(destDir, { recursive: true });

    const d = new Date();
    const stamp = d.toISOString().slice(0, 10); // YYYY-MM-DD
    const dest = path.join(destDir, `${stamp}-${sessionId}.jsonl`);
    fs.copyFileSync(transcript, dest); // overwrite = keeps latest state of same session

    // Ensure raw transcripts are git-ignored by default (they can contain secrets).
    const gi = path.join(cwd, ".audit", ".gitignore");
    if (!fs.existsSync(gi)) {
      fs.writeFileSync(gi, "sessions/\n"); // reports/ and context/ stay commit-able
    }

    // Retention: keep newest 40 archives per project.
    const files = fs.readdirSync(destDir).filter(f => f.endsWith(".jsonl")).sort();
    while (files.length > 40) fs.unlinkSync(path.join(destDir, files.shift()));
  } catch (_) { /* never block session end */ }
  process.exit(0);
}

let buf = "";
process.stdin.on("data", c => (buf += c));
process.stdin.on("end", () => main(buf));
setTimeout(() => main(buf), 3000); // safety: don't hang if stdin never closes
