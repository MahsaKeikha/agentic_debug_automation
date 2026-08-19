from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

WORKSPACE = Path(__file__).resolve().parent / "examples" / "sample_workspace"
INCIDENTS_DIR = WORKSPACE / "incidents"
LOGS_DIR = WORKSPACE / "logs"
SCRIPTS_DIR = WORKSPACE / "scripts"
NOTES_DIR = WORKSPACE / "notes"
DRAFTS_DIR = WORKSPACE / "drafts"
EXPORTS_DIR = WORKSPACE / "exports"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.2


@dataclass
class AgentConfig:
    workspace: Path = field(default_factory=lambda: WORKSPACE)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (INCIDENTS_DIR, LOGS_DIR, SCRIPTS_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR):
            d.mkdir(parents=True, exist_ok=True)
