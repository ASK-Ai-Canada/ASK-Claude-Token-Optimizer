<div align="center">

<img src="assets/hero.svg" alt="ASK Token Optimizer" width="100%"/>

# ATO

> ATO is a **freemium** product from **ASK-Ai** — free for individuals and teams under CAD $100K, commercially licensed above. Proceeds from enterprise licensing go toward raising technology literacy in local communities and paying independent developers through our bounty program. Every commercial seat helps fund someone else's first commit.
>
> *— ASK-Ai Team Canada*

**Stop paying for tokens Claude never needed to see.**

*Proprietary binary · licensed under [Community / Commercial terms](LICENSE) · free under CAD $100K annual revenue*

<!-- dynamic — update automatically from GitHub -->
[![Stars](https://img.shields.io/github/stars/ASK-Ai-Canada/ASK-Claude-Token-Optimizer?style=for-the-badge&labelColor=2B2F36&color=C44D00&label=stars)](https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/stargazers)
[![Forks](https://img.shields.io/github/forks/ASK-Ai-Canada/ASK-Claude-Token-Optimizer?style=for-the-badge&labelColor=2B2F36&color=C44D00&label=forks)](https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/network/members)
[![Downloads](https://img.shields.io/github/downloads/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/total?style=for-the-badge&labelColor=2B2F36&color=C44D00&label=downloads)](https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/releases)
[![Latest release](https://img.shields.io/github/v/release/ASK-Ai-Canada/ASK-Claude-Token-Optimizer?style=for-the-badge&labelColor=2B2F36&color=C44D00&label=latest)](https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/releases/latest)
[![Issues](https://img.shields.io/github/issues/ASK-Ai-Canada/ASK-Claude-Token-Optimizer?style=for-the-badge&labelColor=2B2F36&color=C44D00&label=issues)](https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/issues)

<!-- static — stack + platform · for-the-badge = beveled rounded pills -->
![Rust](https://img.shields.io/badge/Rust-2021-6366F1?style=for-the-badge&labelColor=2B2F36&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8%2B-6366F1?style=for-the-badge&labelColor=2B2F36&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows%20%7C%20Pi4-00896A?style=for-the-badge&labelColor=2B2F36)
![Local](https://img.shields.io/badge/Runs-100%25%20Local%20%C2%B7%20Offline-00896A?style=for-the-badge&labelColor=2B2F36)
![License](https://img.shields.io/badge/License-Community%20%2F%20Commercial-00896A?style=for-the-badge&labelColor=2B2F36)

<br/>

[![Download](https://img.shields.io/badge/DOWNLOAD-LATEST%20RELEASE-C44D00?style=for-the-badge&labelColor=2B2F36)](https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer/releases/latest)&nbsp;
[![Install Guide](https://img.shields.io/badge/INSTALL-GUIDE-6366F1?style=for-the-badge&labelColor=2B2F36)](README-LLM-install-guide.md)&nbsp;
[![Performance](https://img.shields.io/badge/SEE-YOUR%20SAVINGS-00896A?style=for-the-badge&labelColor=2B2F36)](#performance--live-audit-data)&nbsp;
[![Commercial](https://img.shields.io/badge/COMMERCIAL-LICENSE-C44D00?style=for-the-badge&labelColor=2B2F36)](mailto:licensing@ask-ai.ca)

</div>

---

## The problem

Every time Claude Code runs a command — `git status`, `grep`, `ls`, `cargo build` — the full output lands in the context window. A single grep across a large codebase can dump **250,000 tokens of noise** that Claude processes, charges you for, and largely ignores.

That's not a Claude problem. That's a plumbing problem. And it's solvable before it reaches Claude.

---

## What ASK Token Optimizer does

It sits between your terminal and Claude Code as a lightweight hook. Before Claude sees a command's output, the optimizer tidies it: repeated paths are named once, padding goes, and very long results are shortened with a note saying where the full copy is.

<img src="assets/how-it-works.svg" alt="How it works — Your Shell → ATO → Claude Code" width="100%"/>

No API key. Your commands, code and output are processed on your machine and never leave it.

---

## Licensing — free under $100K, commercial above

A single codebase. Two licenses. The engine is identical in both tiers — nothing is locked or degraded in the free version.

| | **Community** | **Commercial** |
|---|---|---|
| Who | Individuals + companies under **CAD $100K** annual revenue | Companies at or above **CAD $100K** for business use |
| Cost | Free, forever | **$25 / seat / year (USD or CAD)** · **first month free** · auto-renews yearly · **no card gate** — self-serve checkout or invoice; usage is never blocked |
| Engine | Full, unlimited | Same engine |
| Support | Community | SLA · priority fixes · dedicated contact · private channel |

> Installing or running the software constitutes acceptance of the [LICENSE](LICENSE). Governing law: Canada. Commercial licensing: **licensing@ask-ai.ca**

---

## Getting started

**Homebrew** (macOS · Linux) — one line:

```bash
brew install ASK-Ai-Canada/tap/ask-token-optimizer
```

Or download the latest release, then from that folder:

```bash
./setup.sh        # Linux · macOS · Pi4 · Alpine/musl
.\install.ps1     # Windows (PowerShell)
```

The installer fetches the checksum-verified binary, creates the `ask` shortcut, and offers to wire the Claude Code hooks for you. Then:

```bash
ask --version
ask audit          # your cumulative savings
ask update --check # is there a newer version? changes nothing
ask update --yes   # install it
```

<div align="center">
<img src="assets/install-flow.svg" alt="Windows install flow — accept the license, register, auto-install, verified" width="900"/>
</div>


**Prefer your agent to install it?** Hand Claude Code, Cursor, or Cline the machine-readable guide — it audits your environment and wires everything, asking before it changes anything:

```text
Follow README-LLM-install-guide.md in this repo to install and configure ASK Token Optimizer.
```

**Full install, hook wiring, updating, and troubleshooting → [README-LLM-install-guide.md](README-LLM-install-guide.md).**

---

## Telemetry

Once a **week** ATO sends savings totals, never your commands, code or files. Community totals are stored without your name or email. Commercial totals are tied to your account for your savings report.

| | Shared | Stays on your machine |
|---|---|---|
| Weekly totals | Tokens before and after · run count · OS · version | Everything else |

On the Community license the totals are included and cannot be turned off. A commercial license can opt out with `DO_NOT_TRACK=1` or `[telemetry] enabled = false` in `~/.config/ask/config.toml`.

---

## Support

Community support for the Community license. Commercial customers: SLA-backed support — include `ask --version` in any issue report. **licensing@ask-ai.ca**

---

## Hooks + audits

Local and fail-open: if ATO is missing or fails, the command runs as if ATO were not there.

- **PreToolUse → `ask-rewrite`** runs commands that read, build or test through ATO (`grep`, `find`, `git log`, `git diff`, `ls`, `curl`, test runs).
- **It never approves a command.** Your Claude Code permission rules decide, as without ATO. `git push`, installs and deletes are left alone.

Claude Code may ask before it runs a swapped command. To allow the ones that only read, add these to `permissions.allow` in `~/.claude/settings.json`:

```json
"Bash(ask git status *)", "Bash(ask git log *)", "Bash(ask git diff *)", "Bash(ask ls *)", "Bash(ask grep *)"
```

Installer wires both into `settings.json`. No daemon, no network, no API key. Disable = drop hook block, re-run installer to restore.

**Audit trail** — every optimized run logged local at `~/.local/share/ask/history.db`, each row version-stamped:

- `ask audit` → cumulative savings since install
- `ask audit --graph` → daily trend
- `ask audit --by-version` → savings per release, upgrade-over-upgrade

The log is yours: on your disk, readable with SQLite. Only the weekly totals above are sent.

---

## What you save

ATO saves most when a command prints a lot. Short output passes through as it is.

| Command | Saved (one test project, ATO 0.5.5) |
|---|---|
| `grep -rn` with thousands of matches | 84–85% |
| `grep -rn` with hundreds of matches | 37–38% |
| `diff` of two large files | 85% |
| Full `git log` | 48% |
| JSON from `curl` | 46% |
| `find` | 28–36% |
| `ls -la` | 8–20% |
| Short output, source files | 0% |
| **All 60 test commands together** | **about 50%** |

These are savings on command output, not on your whole Claude bill. Run `ask audit` after a day to see your own number.

**Nothing is cut in silence.** When a result is too long, ATO shows part of it, says what is missing, and names the file on your machine that holds all of it.

---

<div align="center">

**ATO** · by **ASK-Ai** · [LICENSE](LICENSE) · Free under CAD $100K · Commercial above

</div>
