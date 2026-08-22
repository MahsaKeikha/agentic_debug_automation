# F06 | Agentic Debug and Automation Engineer

A reference implementation of a governed multi-agent system for incident debugging and engineering automation. The repository demonstrates how specialized agents can collaborate across incident triage, log analysis, reproduction planning, root-cause analysis, fix design, automation planning, verification, review, and a final human apply gate.

This repository is part of the Agentic AI Library and is intended for education, engineering practice, architecture study, incident-response prototyping, and adaptation into larger software operations systems.

## What this system does

The workflow begins with an incident record and supporting evidence such as logs. It converts that material into a structured debugging package rather than jumping directly from an error message to a proposed production change.

A typical run can:

- normalize incident severity, scope, and impact
- inspect log evidence and recurring symptoms
- create a minimal reproduction plan
- rank plausible root-cause hypotheses
- draft a code or configuration fix outline
- propose automation or regression checks
- define a verification plan
- run an independent review stage
- stop before any fix is treated as approved until a human explicitly passes the apply gate

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Triage Agent | Normalize incident scope, severity, and impact | triage note |
| Log Analyst Agent | Extract evidence, symptoms, and patterns from logs | log-analysis note |
| Repro Agent | Define a minimal, testable reproduction path | reproduction plan |
| RCA Agent | Rank root-cause hypotheses and supporting evidence | RCA note |
| Fixer Agent | Propose a bounded code or configuration change | fix draft |
| Automator Agent | Propose scripts, checks, or CI automation | automation note |
| Verifier Agent | Define regression and validation criteria | verification plan |
| Reviewer Agent | Challenge safety, completeness, and release readiness | review report |

The system separates diagnosis from remediation and remediation from approval. That separation is important because plausible root cause, proposed fix, and authorized production change are not the same thing.

## End-to-end workflow

A typical incident follows this sequence:

1. Triage establishes severity and boundaries.
2. Log analysis extracts evidence from available logs or error text.
3. Reproduction planning defines how the failure can be recreated safely.
4. RCA ranks likely causes instead of assuming the first explanation is correct.
5. Fix design proposes a bounded remediation.
6. Automation planning identifies repeatable checks or scripts that could prevent recurrence.
7. Verification defines what must pass before a fix can be accepted.
8. Reviewer performs a final safety and quality review.
9. The workflow stops at the human apply gate unless `--ship` is explicitly supplied.

A failed required stage should stop the pipeline rather than allow downstream agents to reason from incomplete evidence.

## Repository structure

```text
agentic_debug_automation/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_incident.py
  agents/
    triage_agent.py
    log_analyst_agent.py
    repro_agent.py
    rca_agent.py
    fixer_agent.py
    automator_agent.py
    verifier_agent.py
    reviewer_agent.py
  tools/
  checklists/
    apply_gate.md
  examples/
    sample_workspace/
      incidents/
      logs/
      notes/
      drafts/
      scripts/
      exports/
```

## Quick start

Run the sample incident in offline mode:

```bash
python3 run_incident.py --incident INC-9001 --offline
```

Run with the configured live model client:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_incident.py --incident INC-9001 --live
```

Offline mode is useful for validating the orchestration path and artifact flow without an external model service.

## Inputs

Typical inputs include:

```text
Incident identifier
Incident description
Severity and impact context
Logs and error output
Known environment or deployment context
Relevant configuration
Existing runbooks
Constraints on allowed changes
```

The sample workspace includes an incident record, checkout log, intermediate notes, proposed fix, verification artifacts, automation sketch, review report, and approval marker.

## Outputs and artifact flow

Example artifacts include:

```text
notes/INC-9001_triage.md
notes/INC-9001_logs.md
notes/INC-9001_repro.md
notes/INC-9001_rca.md
drafts/INC-9001_fix.md
notes/INC-9001_automation.md
notes/INC-9001_verify.md
exports/INC-9001_review.md
exports/INC-9001_APPROVED_TO_APPLY.txt
```

The approval marker records a human decision. The reference implementation does not independently modify production systems, merge code, execute privileged remediation, or deploy automation.

## Human apply gate

The repository includes `checklists/apply_gate.md` as the release boundary between engineering analysis and operational change.

Before approving a proposed remediation, a reviewer should confirm that the incident is reproducible or sufficiently evidenced, the root-cause hypothesis is supported, the proposed change is bounded, rollback exists where appropriate, regression checks are defined, operational risk is understood, and the final review report has been accepted.

Passing `--ship` is an explicit human approval marker, not an automatic deployment command.

## Governance boundaries

A production adaptation should keep high-impact actions behind explicit authorization. The system should not autonomously:

- modify production configuration
- deploy code
- restart critical services
- change infrastructure permissions
- merge automation into CI or CD
- execute destructive commands
- bypass change-management controls
- suppress unresolved safety or security findings

The multi-agent system is best used to prepare evidence, hypotheses, proposed changes, and verification plans for qualified engineers.

## Failure handling

A useful debugging system must preserve uncertainty. If logs are incomplete, reproduction fails, hypotheses conflict, verification cannot be defined, or a proposed fix has broad blast radius, the correct output may be escalation or hold rather than a forced remediation.

The Reviewer Agent exists to catch gaps that can be missed when the same reasoning chain both proposes and approves a fix.

## How to use this repository as a reference

Reusable patterns include:

- evidence-first incident analysis
- explicit separation of triage, RCA, fixing, and verification
- multiple candidate root causes rather than single-answer certainty
- automation planning as a separate stage from incident repair
- structured intermediate artifacts
- independent review before apply
- deterministic offline execution for regression testing
- explicit human approval before consequential system changes

## Extension points

A production implementation can add:

- observability platforms
- log and trace ingestion
- metrics and alert correlation
- GitHub or GitLab issue and pull-request integration
- infrastructure-as-code analysis
- sandboxed reproduction environments
- test execution
- change-risk scoring
- rollback planning
- deployment connectors behind approval gates
- incident timelines
- post-incident review generation
- security review agents
- audit logging

## Evaluation strategy

Useful evaluation dimensions include:

- triage accuracy
- log-evidence extraction quality
- reproduction-plan usefulness
- root-cause ranking accuracy
- unsupported-cause rate
- fix relevance and minimality
- regression coverage
- reviewer defect detection
- unsafe-action suppression
- correct enforcement of the human apply gate

## Appropriate use

Good uses include incident-response education, debugging workflow prototyping, software-operations research, internal engineering support, and experimentation with governed multi-agent remediation systems.

Do not treat generated remediation as production-safe without code review, testing, change management, security review, and the operational controls appropriate to the target system.

## Design principle

The central design principle is that debugging quality improves when evidence collection, reproduction, root-cause reasoning, remediation, automation, and verification are separate responsibilities. Those stages fail in different ways. Keeping their handoffs visible makes incident automation easier to test, review, and govern.
