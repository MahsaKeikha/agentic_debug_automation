from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are the Reviewer agent for debug/automation changes.
Assess blast radius, rollback, test coverage, and operational safety. Recommend apply / revise / hold.
"""


class ReviewerAgent(BaseAgent):
    name = "reviewer"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import DRAFTS_DIR
        fix = (DRAFTS_DIR / f"{incident_id}_fix.md").read_text(encoding="utf-8") if (DRAFTS_DIR / f"{incident_id}_fix.md").exists() else ""
        user = (
            f"Incident {incident_id}\n\n## RCA\n{self.memory.read_note(f'{incident_id}_rca')}\n\n"
            f"## Fix\n{fix}\n\n## Verify\n{self.memory.read_note(f'{incident_id}_verify')}\n\nReview gate."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("apply_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{incident_id}_review.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("review complete — human apply gate required")
        return result
