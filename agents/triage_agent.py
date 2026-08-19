from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Triage agent for debug engineering.
Normalize severity, scope, impact, and urgency from the incident file. Do not invent metrics.
"""


class TriageAgent(BaseAgent):
    name = "triage"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_incident(incident_id)
        if not raw:
            result.ok = False
            result.output = f"Incident {incident_id} not found"
            return result
        resp = self._complete(SYSTEM, f"Incident {incident_id}:\n\n{raw}\n\nTriage.")
        path = self.memory.write_note(f"{incident_id}_triage", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
