from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Verifier agent.
Define validation: tests, canary metrics, success criteria, and when to roll back.
"""


class VerifierAgent(BaseAgent):
    name = "verifier"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import DRAFTS_DIR
        fix = (DRAFTS_DIR / f"{incident_id}_fix.md").read_text(encoding="utf-8") if (DRAFTS_DIR / f"{incident_id}_fix.md").exists() else ""
        user = (
            f"Incident {incident_id}\n\n## Fix\n{fix}\n\n"
            f"## Automation\n{self.memory.read_note(f'{incident_id}_automation')}\n\nVerification plan."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{incident_id}_verify", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
