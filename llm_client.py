from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict, Optional
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (config.api_key or os.getenv("ANTHROPIC_API_KEY"))
        self._client = None
        if not self.offline:
            try:
                import anthropic
                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text, model=model, offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in ("triage", "log", "repro", "rca", "fix", "automat", "verif", "review"):
            if key in s:
                role = {
                    "log": "log_analyst",
                    "automat": "automator",
                    "verif": "verifier",
                    "review": "reviewer",
                }.get(key, key)
                break
        iid = re.search(r"(INC-\d+)", user)
        inc = iid.group(1) if iid else "INC-XXXX"
        templates = {
            "triage": (
                f"## Triage {inc}\n- Severity: SEV-2\n- Scope: checkout API intermittent 500s\n"
                f"- Impact: ~5% requests, one region\n- Owner: platform on-call\n"
            ),
            "log_analyst": (
                f"## Log analysis {inc}\n"
                f"- Signature: TimeoutError contacting payments-svc\n"
                f"- Pattern: spikes every ~15m\n- Correlation: deploy window overlap\n"
            ),
            "repro": (
                f"## Repro plan {inc}\n"
                f"1. Call POST /checkout with valid cart in staging\n"
                f"2. Inject 300ms delay to payments-svc mock\n"
                f"3. Observe client timeout vs retry budget\n"
            ),
            "rca": (
                f"## RCA hypotheses {inc}\n"
                f"1. Client timeout < p99 payments latency (likely)\n"
                f"2. Connection pool exhaustion (possible)\n"
                f"3. Bad deploy config (check flags)\n"
            ),
            "fix": (
                f"## Fix proposal {inc}\n"
                f"- Raise checkout timeout moderately OR add jittered retries\n"
                f"- Add metric: payments_latency_vs_client_budget\n"
                f"- Feature flag for safe rollout\n"
            ),
            "automator": (
                f"## Automation sketch {inc}\n"
                f"- CI job: synthetic checkout with latency injection\n"
                f"- Alert: error rate > 1% for 5m\n"
                f"- Script stub: scripts/check_checkout_timeouts.py\n"
            ),
            "verifier": (
                f"## Verification {inc}\n"
                f"- Unit: retry budget math\n- Integration: mock slow payments\n"
                f"- Canary: 5% traffic, watch 500 rate\n"
            ),
            "reviewer": (
                f"## Review gate {inc}\n"
                f"- Blast radius considered: yes\n- Rollback plan: flag off\n"
                f"- Ready to apply: pending human approval\n"
            ),
            "general": f"[offline debug] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text, model="offline-standin", offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )
