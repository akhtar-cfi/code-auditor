#!/usr/bin/env node
/**
 * Regenerates the data embedded in .audit/dashboard.html from every audit
 * report in .audit/reports/*.json. The dashboard's look/markup is left intact;
 * only the <script id="audit-data"> JSON block is replaced.
 *
 * Run from the project root:  node .claude/scripts/build-dashboard.js
 * (The dashboard renders itself from that data — newest audit first.)
 */
const fs = require("fs");
const path = require("path");

const root = process.cwd();
const reportsDir = path.join(root, ".audit", "reports");
const dash = path.join(root, ".audit", "dashboard.html");

if (!fs.existsSync(reportsDir)) {
  console.error("No .audit/reports/ directory — run an audit first.");
  process.exit(1);
}
if (!fs.existsSync(dash)) {
  console.error("No .audit/dashboard.html to update. (Expected the dashboard template to exist.)");
  process.exit(1);
}

const reports = fs.readdirSync(reportsDir)
  .filter(f => f.endsWith(".json"))
  .map(f => {
    try { return JSON.parse(fs.readFileSync(path.join(reportsDir, f), "utf8")); }
    catch (e) { console.warn(`Skipping unparseable report: ${f} (${e.message})`); return null; }
  })
  .filter(Boolean)
  .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));

if (!reports.length) {
  console.error("Found .audit/reports/ but no valid JSON reports inside.");
  process.exit(1);
}

const payload = { generated: new Date().toISOString().slice(0, 10), reports };
const json = JSON.stringify(payload, null, 0);

let html = fs.readFileSync(dash, "utf8");
const re = /(<script id="audit-data" type="application\/json">)([\s\S]*?)(<\/script>)/;
if (!re.test(html)) {
  console.error('Could not find the <script id="audit-data"> block in dashboard.html.');
  process.exit(1);
}
html = html.replace(re, (_m, open, _old, close) => `${open}\n${json}\n${close}`);
fs.writeFileSync(dash, html);
console.log(`Dashboard updated: embedded ${reports.length} report(s), latest score ${reports[0].score}/${reports[0].grade}.`);
