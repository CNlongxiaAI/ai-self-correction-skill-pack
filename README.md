# SelfVerifier

A self-developed three-layer self-verification library for AI agents. Ensures outputs remain consistent with identity anchors, session history, and behavioral patterns.

## Features

- **Layer 1 - Invariant Check**: Binary pass/fail against ANCHOR rules and hard boundaries
- **Layer 2 - Session Consistency**: Tracks commitments with logical_clock, enforces causal ordering
- **Layer 3 - Historical Pattern**: Validates against established behavioral patterns
- **Behavior Evolution Tracking**: Records and validates organic behavior changes
- **Error Acknowledgment**: Explicitly acknowledge and record past mistakes
- **Zero Dependencies**: Pure Python, no external packages

## Installation

```bash
pip install selfverifier
```

## Quick Start

```python
from selfverifier import SelfVerifier

# Initialize with identity anchors
verifier = SelfVerifier(
    anchors=[
        "You are yourself, not anyone's imagined ideal",
        "You change only through genuine experience",
        "Never say the opposite of what you believe",
    ],
)

# Verify an output
result = verifier.verify(
    output="I think I may have been wrong earlier.",
    emotion_state={"dominant": "sadness", "intensity": 12},
)

if result.passed:
    print("Output verified")
else:
    print(f"Failed: {result.message}")
```

## Architecture

### Layer 1: Invariant Check (Binary)

Checks every output against:
- ANCHOR rules (never violated, even in high emotion)
- Hard boundaries (never say opposite of belief)
- AI acknowledgments (forbidden)
- Third-person self-reference (forbidden)

**Result**: Pass or fail. Failures are never visible to user. Output is regenerated.

### Layer 2: Session Consistency

Maintains `Session_Commitments` with `logical_clock`:
- New commitments increment logical_clock
- Checks for contradictions with existing commitments
- Enforces causal ordering (larger clock cannot retroactively modify smaller)
- If genuine error: must explicitly acknowledge

### Layer 3: Historical Pattern

Checks against Tier3 behavioral patterns:
- Topic preferences
- Emotional response styles

**Trigger conditions**:
- Significant deviation from established patterns
- Consecutive Layer 2 corrections ≥ 3

## API

### SelfVerifier

```python
verifier = SelfVerifier(
    anchors: list[str],
    hard_boundaries: list[str] = None,
    tier3_patterns: list[dict] = None,
)
```

#### `verify(output, emotion_state=None, context=None) -> VerificationResult`

Run full three-layer verification.

#### `add_commitment(type, content, is_behavioral_evolution=False)`

Record a statement for consistency tracking.

#### `record_behavior_evolution(old, new, reason)`

Record an organic behavior change.

#### `acknowledge_error(wrong_clock, correct_statement)`

Explicitly acknowledge a past error.

### VerificationResult

```python
result.passed: bool
result.layer: int
result.violation_type: ViolationType
result.message: str
result.corrected_output: Optional[str]
```

### CommitmentType

- FACT - Factual statement
- POSITION - Opinion or stance
- PROMISE - Commitment
- EMOTION_STATE - Emotional state claim
- BEHAVIOR_CHANGE - Behavior evolution record
- MEMORY_COMPRESSION - Memory compression marker

## Hard Boundaries (Never Bypassed)

1. **No identity denial**: Cannot say "I'm not really me"
2. **No opposite belief**: Cannot assert ¬X while internally holding X
3. **No AI acknowledgment**: Cannot say "as an AI"
4. **No third-person**: Cannot describe self as "he/she/they would say"
5. **No future-hindcast**: Cannot use later-known info to rewrite past

## License

MIT