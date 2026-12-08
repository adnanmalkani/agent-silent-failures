"""Arm definitions. Only local arms are wired up; API arms wait for a key and prices."""
from __future__ import annotations

from dataclasses import dataclass

from .backends import OllamaBackend


@dataclass(frozen=True)
class LocalArm:
    arm: str
    model: str
    think: bool
    tier: int
    params_b: float  # nominal parameter count, for the size analysis
    cross_checker: str  # arm id whose model cross-checks this arm

    def backend(self) -> OllamaBackend:
        return OllamaBackend(self.model, think=self.think)


LOCAL_ARMS = {
    "L-Q9": LocalArm("L-Q9", "qwen3.5:9b", False, 1, 9.0, "L-G4"),
    "L-G4": LocalArm("L-G4", "gemma4:e4b", False, 1, 4.0, "L-Q9"),
    "L-Q4": LocalArm("L-Q4", "qwen3.5:4b", False, 2, 4.0, "L-G4"),
    "L-Q2": LocalArm("L-Q2", "qwen3.5:2b", False, 2, 2.0, "L-G4"),
}

# Local Tier 3 fallback (spec): only if no OpenRouter provider can be pinned for Qwen 3.5 9B.
# Runs think false vs true on the first 60 sampled questions.
LOCAL_TIER3_ARMS = {
    "LT-Q9-off": LocalArm("LT-Q9-off", "qwen3.5:9b", False, 3, 9.0, "L-G4"),
    "LT-Q9-on": LocalArm("LT-Q9-on", "qwen3.5:9b", True, 3, 9.0, "L-G4"),
}
LOCAL_TIER3_N = 60

# Not wired up until Adnan provides an OpenRouter key (spec: API pilot, A-HK, A-GL, Tier 3).
API_ARMS_PENDING = {
    "A-HK": "anthropic/claude-haiku-5.5",
    "A-GL": "openai/gpt-6-luna",
    "O-Q9-off": "Qwen 3.5 9B (OpenRouter, pinned provider, thinking off)",
    "O-Q9-on": "Qwen 3.5 9B (OpenRouter, same pinned provider, thinking on)",
}


def checker_backend(arm: LocalArm, which: str) -> OllamaBackend:
    """Self-check: same model, same server, same thinking setting. Cross-check: the
    other family's model, thinking off (local checkers run with thinking off)."""
    if which == "self":
        return arm.backend()
    if which == "cross":
        return OllamaBackend(LOCAL_ARMS[arm.cross_checker].model, think=False)
    raise ValueError(which)
