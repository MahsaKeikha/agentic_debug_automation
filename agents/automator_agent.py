from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Automator agent.
Propose automation: CI check, alert, or small script sketch to prevent recurrence.
Keep scripts illustrative; human reviews before production use.
"""


class AutomatorAgent(BaseAgent):
    name = "automator"

    def run(self, incident_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Incident {incident_id}\n\n## Fix\n{self.memory.read_note(f'{incident_id}_fix') if False else ''}\n"
            f"## RCA\n{self.memory.read_note(f'{incident_id}_rca')}\n\n"
            f"## Fix draft\n{self.memory.read_note(f'{incident_id}_fix')}\n\nAutomation plan."
        )
        # fix read of draft
        from config import DRAFTS_DIR
        fix = (DRAFTS_DIR / f"{incident_id}_fix.md").read_text(encoding="utf-8") if (DRAFTS_DIR / f"{incident_id}_fix.md").exists() else ""
        user = (
            f"Incident {incident_id}\n\n## RCA\n{self.memory.read_note(f'{incident_id}_rca')}\n\n"
            f"## Fix\n{fix}\n\nAutomation plan + optional script sketch."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{incident_id}_automation", resp.text)
        script = (
            "#!/usr/bin/env python3\n"
            '"""Illustrative check — not production-ready."""\n'
            "def main():\n"
            f"    print('synthetic check for {incident_id}')\n"
            "    return 0\n\n"
            "if __name__ == '__main__':\n"
            "    raise SystemExit(main())\n"
        )
        spath = self.memory.write_script(f"check_{incident_id.lower().replace('-', '_')}.py", script)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        result.artifacts["script"] = str(spath)
        return result
