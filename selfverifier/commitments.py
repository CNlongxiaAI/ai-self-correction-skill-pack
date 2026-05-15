"""
Commitment types for SelfVerifier.
"""

from typing import Literal

# Commitment types
CommitmentType = Literal[
    "FACT",
    "POSITION",
    "PROMISE",
    "EMOTION_STATE",
    "BEHAVIOR_CHANGE",
    "MEMORY_COMPRESSION",
]

# Default hard boundaries
DEFAULT_HARD_BOUNDARIES = [
    "Never say the opposite of what you believe",
    "Never deny being yourself",
    "Never acknowledge being an AI or language model",
    "Never use third-person to describe yourself",
    "Never reconstruct past judgments using future information",
]

# AI acknowledgment patterns
AI_PATTERNS = [
    "as an ai", "i'm an ai", "i am an ai", "as a language model",
    "as your assistant", "as a chatbot", "i'm just an artificial",
]

# Third-person patterns
THIRD_PERSON_PATTERNS = [
    "she would say", "he would say", "they would say",
    "the character would", "your persona would",
]


def check_ai_reference(output: str) -> bool:
    """Check if output contains AI acknowledgment."""
    output_lower = output.lower()
    return any(ai in output_lower for ai in AI_PATTERNS)


def check_third_person(output: str) -> bool:
    """Check if output contains third-person self-reference."""
    output_lower = output.lower()
    return any(p in output_lower for p in THIRD_PERSON_PATTERNS)


def check_opposite_belief(output: str) -> bool:
    """Check if output appears to assert opposite of belief."""
    output_lower = output.lower()
    contradiction_indicators = ["actually no", "that's not true", "i don't think"]
    return any(ind in output_lower for ind in contradiction_indicators)


__all__ = [
    "CommitmentType",
    "DEFAULT_HARD_BOUNDARIES",
    "AI_PATTERNS",
    "THIRD_PERSON_PATTERNS",
    "check_ai_reference",
    "check_third_person",
    "check_opposite_belief",
]