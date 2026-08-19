from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import DebugMemory
from llm_client import LLMClient
from agents.triage_agent import TriageAgent
from agents.log_analyst_agent import LogAnalystAgent
from agents.repro_agent import ReproAgent
from agents.rca_agent import RCAAgent
from agents.fixer_agent import FixerAgent
from agents.automator_agent import AutomatorAgent
from agents.verifier_agent import VerifierAgent
from agents.reviewer_agent import ReviewerAgent


@dataclass
class IncidentRunReport:
    incident_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[debug-auto] {msg}")


class DebugOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = DebugMemory()
        self.llm = LLMClient(self.config)
        self.triage = TriageAgent(self.config, self.memory, self.llm)
        self.logs = LogAnalystAgent(self.config, self.memory, self.llm)
        self.repro = ReproAgent(self.config, self.memory, self.llm)
        self.rca = RCAAgent(self.config, self.memory, self.llm)
        self.fixer = FixerAgent(self.config, self.memory, self.llm)
        self.automator = AutomatorAgent(self.config, self.memory, self.llm)
        self.verifier = VerifierAgent(self.config, self.memory, self.llm)
        self.reviewer = ReviewerAgent(self.config, self.memory, self.llm)

    def run(self, incident_id: str, *, ship: bool = False) -> IncidentRunReport:
        report = IncidentRunReport(incident_id=incident_id)
        pipeline = [
            ("triage", lambda: self.triage.run(incident_id)),
            ("log_analyst", lambda: self.logs.run(incident_id)),
            ("repro", lambda: self.repro.run(incident_id)),
            ("rca", lambda: self.rca.run(incident_id)),
            ("fixer", lambda: self.fixer.run(incident_id)),
            ("automator", lambda: self.automator.run(incident_id)),
            ("verifier", lambda: self.verifier.run(incident_id)),
            ("reviewer", lambda: self.reviewer.run(incident_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{incident_id}_APPROVED_TO_APPLY.txt",
                f"Human approved apply path for {incident_id}. Still requires normal change management.\n",
            )
            report.log("APPROVED TO APPLY — use real CI/CD + on-call process")
        else:
            report.log("HUMAN APPLY GATE: review fix + automation + review report, then --ship")
        return report
