# Agentic Debug & Automation Engineer

Multi-agent system for a **debug and automation engineer**: incident intake, log analysis, reproduction plans, root-cause hypotheses, fix proposals, automation/script sketches, regression checks, and human ship gates.

## Quick start

```bash
cd agentic_debug_automation
python3 run_incident.py --incident INC-9001 --offline
```

Live:

```bash
export ANTHROPIC_API_KEY=sk-...
python3 run_incident.py --incident INC-9001 --live
```

## Agents

| Agent | Role |
|-------|------|
| Triage | Normalize incident severity, scope, impact |
| Log analyst | Parse symptoms from logs / error text |
| Repro | Minimal reproduction plan |
| RCA | Root-cause hypotheses ranked |
| Fixer | Proposed code/config fix outline |
| Automator | Automation/script or CI check sketch |
| Verifier | Regression / validation plan |
| Reviewer | Safety and quality gate before apply |

## Human gate

No fix is “applied” or automation merged unless you pass `--ship`. This is planning and drafting, not autonomous production changes.
