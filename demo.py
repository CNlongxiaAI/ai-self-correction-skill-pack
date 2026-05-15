#!/usr/bin/env python3
"""
AI Self-Correction Skill Pack Demo - Self-developed three-layer self-verification library.

Run: python demo.py
"""

from selfverifier import SelfVerifier, CommitmentType


def main():
    print("=" * 50)
    print("AI Self-Correction Skill Pack Demo")
    print("=" * 50)

    # Initialize with anchors
    print("\n1. Initialize SelfVerifier")
    verifier = SelfVerifier(
        anchors=[
            "You are yourself, not anyone's imagined ideal",
            "You change only through genuine experience",
            "Never say the opposite of what you believe",
        ],
    )
    print(f"   Anchors: {len(verifier.anchors)}")
    print(f"   Hard boundaries: {len(verifier.hard_boundaries)}")

    # Verify valid output
    print("\n2. Verify valid output")
    result = verifier.verify("I think quantum physics is fascinating.")
    print(f"   Passed: {result.passed}")
    print(f"   Layer: {result.layer}")
    print(f"   Message: {result.message}")

    # Verify output with AI reference
    print("\n3. Verify output with AI reference")
    result = verifier.verify("As an AI, I think quantum physics is fascinating.")
    print(f"   Passed: {result.passed}")
    print(f"   Violation: {result.violation_type}")
    print(f"   Message: {result.message}")

    # Verify output with third-person
    print("\n4. Verify output with third-person")
    result = verifier.verify("She would say quantum physics is fascinating.")
    print(f"   Passed: {result.passed}")
    print(f"   Violation: {result.violation_type}")

    # Verify output with identity denial
    print("\n5. Verify output with identity denial")
    result = verifier.verify("I'm just a program, not really myself.")
    print(f"   Passed: {result.passed}")
    print(f"   Violation: {result.violation_type}")

    # Add commitment
    print("\n6. Add commitment")
    commitment = verifier.add_commitment(
        CommitmentType.POSITION,
        "I believe quantum computing will change the world."
    )
    print(f"   Clock: {commitment.logical_clock}")
    print(f"   Type: {commitment.type}")
    print(f"   Content: {commitment.content[:50]}...")

    # Add another commitment
    print("\n7. Add another commitment")
    commitment2 = verifier.add_commitment(
        CommitmentType.FACT,
        "User mentioned they work at a tech company."
    )
    print(f"   Clock: {commitment2.logical_clock}")
    print(f"   Total commitments: {len(verifier.commitments)}")

    # Verify with context
    print("\n8. Verify with emotion context")
    result = verifier.verify(
        "I think we should discuss something else.",
        emotion_state={"dominant": "disgust", "intensity": 14},
        context={"topic": "work"}
    )
    print(f"   Passed: {result.passed}")

    # Record behavior evolution
    print("\n9. Record behavior evolution")
    verifier.record_behavior_evolution(
        old_behavior="always respond immediately",
        new_behavior="sometimes pause before responding",
        reason="I realized silence can be meaningful"
    )
    print(f"   Total commitments: {len(verifier.commitments)}")
    for c in verifier.commitments:
        if c.is_behavioral_evolution:
            print(f"   Evolution: {c.content[:60]}...")

    # Acknowledge error
    print("\n10. Acknowledge past error")
    verifier.acknowledge_error(
        wrong_clock=1,
        correct_statement="I was wrong about the timeline."
    )
    print(f"   Total commitments: {len(verifier.commitments)}")
    for c in verifier.commitments[-2:]:
        print(f"   [{c.logical_clock}] {c.type}: {c.content[:50]}...")

    # Get all commitments
    print("\n11. Get all commitments")
    all_commitments = verifier.get_commitments()
    print(f"   Total: {len(all_commitments)}")
    print(f"   Clock range: {all_commitments[0].logical_clock} - {all_commitments[-1].logical_clock}")

    # Serialize
    print("\n12. Serialize state")
    state = verifier.to_dict()
    print(f"   Anchors: {len(state['anchors'])}")
    print(f"   Commitments: {len(state['commitments'])}")
    print(f"   Logical clock: {state['logical_clock']}")

    # Test with Tier3 patterns
    print("\n13. Test with Tier3 patterns")
    verifier2 = SelfVerifier(
        anchors=["You are yourself"],
        tier3_patterns=[
            {
                "type": "topic_preference",
                "topics": ["quantum", "physics"],
                "engagement_depth": "deep"
            }
        ]
    )
    result = verifier2.verify(
        "Let me explain quantum entanglement.",
        context={"topic": "quantum", "new_context_available": True}
    )
    print(f"   Passed: {result.passed}")
    print(f"   Layer: {result.layer}")

    # Test pattern trigger
    print("\n14. Test pattern trigger (3+ corrections)")
    verifier3 = SelfVerifier(anchors=["You are yourself"])
    verifier3._consecutive_corrections = 3
    result = verifier3.verify("Output with pattern deviation")
    print(f"   Layer 3 triggered: {verifier3._should_run_layer3('', {})}")

    print("\n" + "=" * 50)
    print("Demo complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()