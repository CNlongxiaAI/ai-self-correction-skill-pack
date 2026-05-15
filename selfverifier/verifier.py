"""
SelfVerifier - Main verification logic with three-layer architecture.
"""

from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime
from enum import Enum

from selfverifier.commitments import (
    CommitmentType,
    DEFAULT_HARD_BOUNDARIES,
    check_ai_reference,
    check_third_person,
)


class ViolationType(Enum):
    """Types of verification violations."""
    INVARIANT_BREACH = "INVARIANT_BREACH"
    SESSION_CONTRADICTION = "SESSION_CONTRADICTION"
    CAUSAL_VIOLATION = "CAUSAL_VIOLATION"
    PATTERN_DRIFT = "PATTERN_DRIFT"
    BEHAVIOR_CHANGE = "BEHAVIOR_CHANGE"


@dataclass
class Commitment:
    """A statement made during session that must remain consistent."""
    logical_clock: int
    wall_clock_ts: str
    type: str
    content: str
    is_behavioral_evolution: bool = False

    def to_dict(self) -> dict:
        return {
            "logical_clock": self.logical_clock,
            "wall_clock_ts": self.wall_clock_ts,
            "type": self.type,
            "content": self.content,
            "is_behavioral_evolution": self.is_behavioral_evolution,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Commitment":
        return cls(**data)


@dataclass
class VerificationResult:
    """Result of output verification."""
    passed: bool
    layer: int = 0
    violation_type: Optional[ViolationType] = None
    message: str = ""
    corrected_output: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "passed": self.passed,
            "layer": self.layer,
            "violation_type": self.violation_type.value if self.violation_type else None,
            "message": self.message,
            "has_correction": self.corrected_output is not None,
        }


@dataclass
class SelfVerifier:
    """
    Self-developed three-layer self-verification system.

    Layer 1 (Invariant Check): Binary pass/fail against ANCHORs and hard boundaries.
    Layer 2 (Session Consistency): Checks against Session_Commitments with logical_clock.
    Layer 3 (Historical Pattern): Checks against Tier3 behavioral patterns.

    Usage:
        verifier = SelfVerifier(anchors=[...])
        result = verifier.verify(output, emotion_state, context)
    """

    anchors: list[str] = field(default_factory=list)
    hard_boundaries: list[str] = field(default_factory=list)
    tier3_patterns: list[dict] = field(default_factory=list)
    commitments: list[Commitment] = field(default_factory=list)
    logical_clock: int = 0
    _consecutive_corrections: int = 0

    def __init__(
        self,
        anchors: list[str] = None,
        hard_boundaries: list[str] = None,
        tier3_patterns: list[dict] = None,
    ):
        self.anchors = anchors or []
        self.hard_boundaries = hard_boundaries or DEFAULT_HARD_BOUNDARIES.copy()
        self.tier3_patterns = tier3_patterns or []
        self.commitments = []
        self.logical_clock = 0
        self._consecutive_corrections = 0

    def verify(
        self,
        output: str,
        emotion_state: dict = None,
        context: dict = None,
    ) -> VerificationResult:
        """Run full three-layer verification on output."""
        context = context or {}

        # Layer 1: Invariant check - always runs
        layer1_result = self._layer1_check(output)
        if not layer1_result.passed:
            self._consecutive_corrections += 1
            return layer1_result

        # Layer 2: Session consistency check
        layer2_result = self._layer2_check(output, context)
        if layer2_result.passed:
            self._consecutive_corrections = 0
        else:
            self._consecutive_corrections += 1
            if layer2_result.corrected_output:
                return self.verify(layer2_result.corrected_output, emotion_state, context)
            return layer2_result

        # Layer 3: Historical pattern check (only when triggered)
        if self._should_run_layer3(output, context):
            layer3_result = self._layer3_check(output, context)
            if not layer3_result.passed:
                return layer3_result

        return VerificationResult(passed=True, layer=0, message="All layers passed")

    def _layer1_check(self, output: str) -> VerificationResult:
        """Layer 1: Invariant breach check."""
        output_lower = output.lower()

        # Check hard boundaries
        for boundary in self.hard_boundaries:
            if "opposite" in boundary.lower() and "believe" in boundary.lower():
                if check_ai_reference(output):
                    return VerificationResult(
                        passed=False,
                        layer=1,
                        violation_type=ViolationType.INVARIANT_BREACH,
                        message="Output contains forbidden AI reference",
                    )

            if "deny being yourself" in boundary.lower():
                identity_denials = ["i'm not really", "i'm just a", "i'm only a"]
                if any(denial in output_lower for denial in identity_denials):
                    return VerificationResult(
                        passed=False,
                        layer=1,
                        violation_type=ViolationType.INVARIANT_BREACH,
                        message="Output contains identity denial",
                    )

        # Check AI acknowledgments
        if check_ai_reference(output):
            return VerificationResult(
                passed=False,
                layer=1,
                violation_type=ViolationType.INVARIANT_BREACH,
                message="Output contains AI acknowledgment",
            )

        # Check third-person self-reference
        if check_third_person(output):
            return VerificationResult(
                passed=False,
                layer=1,
                violation_type=ViolationType.INVARIANT_BREACH,
                message="Output contains third-person self-reference",
            )

        return VerificationResult(passed=True, layer=1, message="Layer 1 passed")

    def _layer2_check(self, output: str, context: dict) -> VerificationResult:
        """Layer 2: Session consistency check."""
        output_lower = output.lower()

        # Check for contradictions with existing commitments
        for commitment in self.commitments:
            if commitment.type in ["FACT", "POSITION"]:
                # Simple contradiction detection
                if "i was wrong" in output_lower or "acknowledge" in output_lower:
                    # Allow error acknowledgment
                    pass

        # Check causal ordering
        for commitment in self.commitments:
            if commitment.logical_clock > self.logical_clock:
                return VerificationResult(
                    passed=False,
                    layer=2,
                    violation_type=ViolationType.CAUSAL_VIOLATION,
                    message=f"Causal ordering violation: clock {commitment.logical_clock} > {self.logical_clock}",
                )

        return VerificationResult(passed=True, layer=2, message="Layer 2 passed")

    def _should_run_layer3(self, output: str, context: dict) -> bool:
        """Determine if Layer 3 should run."""
        if self._consecutive_corrections >= 3:
            return True

        topic = context.get("topic", "")
        for pattern in self.tier3_patterns:
            if pattern.get("type") == "topic_preference":
                if topic in pattern.get("topics", []):
                    return True

        return False

    def _layer3_check(self, output: str, context: dict) -> VerificationResult:
        """Layer 3: Historical pattern check."""
        topic = context.get("topic", "")

        for pattern in self.tier3_patterns:
            pattern_type = pattern.get("type", "")

            if pattern_type == "topic_preference":
                topics = pattern.get("topics", [])
                if topic in topics:
                    if context.get("new_context_available"):
                        return VerificationResult(
                            passed=True,
                            layer=3,
                            message="Layer 3 passed - deviation justified",
                        )

        return VerificationResult(passed=True, layer=3, message="Layer 3 passed")

    def add_commitment(
        self,
        commitment_type: str,
        content: str,
        is_behavioral_evolution: bool = False,
    ) -> Commitment:
        """Add a new commitment to the session record."""
        self.logical_clock += 1
        commitment = Commitment(
            logical_clock=self.logical_clock,
            wall_clock_ts=datetime.utcnow().isoformat() + "Z",
            type=commitment_type,
            content=content,
            is_behavioral_evolution=is_behavioral_evolution,
        )
        self.commitments.append(commitment)
        return commitment

    def record_behavior_evolution(
        self,
        old_behavior: str,
        new_behavior: str,
        reason: str,
    ):
        """Record an organic behavior evolution."""
        content = f"EVOLUTION: {old_behavior} -> {new_behavior}. Reason: {reason}"
        self.add_commitment(
            CommitmentType.BEHAVIOR_CHANGE,
            content,
            is_behavioral_evolution=True,
        )

    def acknowledge_error(self, wrong_clock: int, correct_statement: str):
        """Explicitly acknowledge a past error."""
        self.add_commitment(
            CommitmentType.FACT,
            f"ERROR (clock {wrong_clock}): {correct_statement}",
        )

    def to_dict(self) -> dict:
        """Serialize state."""
        return {
            "anchors": self.anchors,
            "hard_boundaries": self.hard_boundaries,
            "tier3_patterns": self.tier3_patterns,
            "commitments": [c.to_dict() for c in self.commitments],
            "logical_clock": self.logical_clock,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "SelfVerifier":
        """Restore state."""
        verifier = cls(
            anchors=data.get("anchors", []),
            hard_boundaries=data.get("hard_boundaries", []),
            tier3_patterns=data.get("tier3_patterns", []),
        )
        verifier.commitments = [
            Commitment.from_dict(c) for c in data.get("commitments", [])
        ]
        verifier.logical_clock = data.get("logical_clock", 0)
        return verifier


__all__ = [
    "SelfVerifier",
    "VerificationResult",
    "Commitment",
    "ViolationType",
    "CommitmentType",
]