from agents.base import BaseAgent, AgentResult
from tools.log_tools import extract_error_signatures

SYSTEM = """You are the Log analyst agent.
Explain error signatures and patterns. Prefer evidence from provided logs. Mark speculation.
"""


class LogAnalystAgent(BaseAgent):
    name = "log_analyst"

    def run(self, incident_id: str, log_name: str = "", **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        logs = self.memory.list_logs()
        log_text = ""
        if log_name:
            log_text = self.memory.read_log(log_name)
        elif logs:
            log_text = self.memory.read_log(logs[0])
        sigs = extract_error_signatures(log_text)
        sig_text = "\n".join(f"- ({n}) {s}" for s, n in sigs) or "(no signatures)"
        user = (
            f"Incident {incident_id}\n\n## Triage\n{self.memory.read_note(f'{incident_id}_triage')}\n\n"
            f"## Log signatures\n{sig_text}\n\n## Log excerpt\n{log_text[:3000]}\n\nAnalyze."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{incident_id}_logs", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        result.artifacts["signatures"] = sigs
        return result
