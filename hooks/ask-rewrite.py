#!/usr/bin/env python3
"""ASK Token Optimizer PreToolUse hook: runs read-only commands through ASK.

It only swaps the command. It never approves one: Claude Code's own permission rules decide, as without ASK.
Claude Code checks those rules against the swapped command, so anything a "deny" or "ask" rule may cover is left alone.
"""
import json, os, re, shutil, subprocess, sys


def find_ask():
    home = os.path.expanduser("~")
    for p in (shutil.which("ask"), home + "/.local/bin/ask", "/opt/homebrew/bin/ask", "/usr/local/bin/ask",
              "/home/linuxbrew/.linuxbrew/bin/ask", os.path.join(os.environ.get("LOCALAPPDATA", home), "ask", "ask.exe")):
        if p and os.path.isfile(p):
            return p
    return None


def guarded(cmd, cwd):
    """True when a deny or ask rule may be about this command, or when the rules cannot be read."""
    home, files = os.path.expanduser("~"), ["/etc/claude-code/managed-settings.json",
        "/Library/Application Support/ClaudeCode/managed-settings.json", r"C:\Program Files\ClaudeCode\managed-settings.json"]
    dirs, d = [os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(home, ".claude")], os.path.abspath(cwd or ".")
    while True:
        dirs.append(os.path.join(d, ".claude"))
        if os.path.dirname(d) == d:
            break
        d = os.path.dirname(d)
    files += [os.path.join(x, n) for x in dirs for n in ("settings.json", "settings.local.json")]
    text = " ".join(cmd.split())
    for f in files:
        if not os.path.isfile(f):
            continue
        try:
            with open(f, encoding="utf-8-sig") as h:
                perms = json.load(h).get("permissions") or {}
            rules = list(perms.get("deny") or []) + list(perms.get("ask") or [])
        except Exception:
            return True
        for r in rules:
            m = re.match(r"^\s*([\w*]+)\s*(?:\((.*)\))?\s*$", str(r), re.S)
            if not m:
                continue
            tool, body = m.group(1), m.group(2)
            if tool in ("Read", "Grep", "Glob", "*"):
                return True                      # cannot tell which files the command reads
            if tool != "Bash":
                continue
            start = re.split(r"[*:]", body or "")[0].strip()
            if not start or start in text:
                return True
    return False


def main():
    data = json.load(sys.stdin)
    key = "tool_input" if "tool_input" in data else "input"
    cmd = (data.get(key) or {}).get("command")
    ask = find_ask()
    if not cmd or not ask or guarded(cmd, data.get("cwd")):
        return
    r = subprocess.run([ask, "rewrite", cmd], capture_output=True, text=True, encoding="utf-8", timeout=2)
    new = r.stdout.strip()
    if r.returncode != 0 or not new or new == cmd.strip() or "ask " not in new:
        return
    json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": dict(data[key], command=new)}}, sys.stdout)


try:
    main()
except Exception:
    pass
sys.exit(0)
