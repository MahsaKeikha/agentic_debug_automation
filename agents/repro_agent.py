from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Repro agent.
Write a minimal, safe reproduction plan. Prefer staging. No destructive production steps.
"""


class ReproAgent(BaseAgent):
    name = "repro"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Incident {incident_id}\n\n## Incident\n{self.memory.read_incident(incident_id)}\n\n"
            f"## Logs\n{self.memory.read_note(f'{incident_id}_logs')}\n\nRepro plan."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{incident_id}_repro", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
