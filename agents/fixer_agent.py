from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Fixer agent.
Propose a minimal fix outline (code/config/flag). Include risks and rollback. Do not claim the fix is applied.
"""


class FixerAgent(BaseAgent):
    name = "fixer"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Incident {incident_id}\n\n## RCA\n{self.memory.read_note(f'{incident_id}_rca')}\n\n"
            f"## Incident\n{self.memory.read_incident(incident_id)}\n\nFix proposal."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{incident_id}_fix", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
