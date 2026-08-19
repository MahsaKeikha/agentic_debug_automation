from __future__ import annotations
from pathlib import Path
from typing import List
from config import INCIDENTS_DIR, LOGS_DIR, SCRIPTS_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR


class DebugMemory:
    def read_incident(self, incident_id: str) -> str:
        path = INCIDENTS_DIR / f"{incident_id}.md"
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_incident(self, incident_id: str, content: str) -> Path:
        INCIDENTS_DIR.mkdir(parents=True, exist_ok=True)
        path = INCIDENTS_DIR / f"{incident_id}.md"
        path.write_text(content, encoding="utf-8")
        return path

    def read_log(self, name: str) -> str:
        path = LOGS_DIR / (name if name.endswith(".log") or name.endswith(".txt") or name.endswith(".md") else f"{name}.log")
        if not path.exists():
            # try md
            alt = LOGS_DIR / f"{name}.md"
            path = alt if alt.exists() else path
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def list_logs(self) -> List[str]:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        return sorted(p.name for p in LOGS_DIR.iterdir() if p.is_file())

    def write_note(self, name: str, content: str) -> Path:
        NOTES_DIR.mkdir(parents=True, exist_ok=True)
        path = NOTES_DIR / (name if name.endswith(".md") else f"{name}.md")
        path.write_text(content, encoding="utf-8")
        return path

    def read_note(self, name: str) -> str:
        path = NOTES_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_draft(self, name: str, content: str) -> Path:
        DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
        path = DRAFTS_DIR / (name if name.endswith(".md") else f"{name}.md")
        path.write_text(content, encoding="utf-8")
        return path

    def write_script(self, name: str, content: str) -> Path:
        SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
        path = SCRIPTS_DIR / name
        path.write_text(content, encoding="utf-8")
        return path

    def write_export(self, name: str, content: str) -> Path:
        EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
        path = EXPORTS_DIR / name
        path.write_text(content, encoding="utf-8")
        return path
