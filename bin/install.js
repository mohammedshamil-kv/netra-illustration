#!/usr/bin/env node
// Installs the netra-illustration skill into ~/.claude/skills (or the
// folder given with --dir), so Claude Code can use it.
const fs = require('fs');
const os = require('os');
const path = require('path');

const args = process.argv.slice(2);
const i = args.indexOf('--dir');
const root = i >= 0 ? path.resolve(args[i + 1]) : path.join(os.homedir(), '.claude', 'skills');
const dest = path.join(root, 'netra-illustration');
const src = path.join(__dirname, '..', 'skills', 'netra-illustration');

fs.mkdirSync(root, { recursive: true });
fs.rmSync(dest, { recursive: true, force: true });
fs.cpSync(src, dest, { recursive: true });
console.log(`Installed the netra-illustration skill to ${dest}`);
console.log('Restart Claude Code (or start a new session) to pick it up.');
