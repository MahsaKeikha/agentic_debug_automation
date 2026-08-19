from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the RCA agent.
Rank root-cause hypotheses with evidence strength. Separate facts from guesses.
"""


class RCAAgent(BaseAgent):
    name = "rca"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Incident {incident_id}\n\n## Triage\n{self.memory.read_note(f'{incident_id}_triage')}\n\n"
            f"## Logs\n{self.memory.read_note(f'{incident_id}_logs')}\n\n"
            f"## Repro\n{self.memory.read_note(f'{incident_id}_repro')}\n\nRCA hypotheses."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{incident_id}_rca", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
