"""
SelfVerifier - Self-developed three-layer self-verification library.

Author: Self-developed
License: MIT
"""

from selfverifier.verifier import SelfVerifier, VerificationResult, Commitment, ViolationType
from selfverifier.commitments import CommitmentType

__version__ = "1.0.0"

__all__ = [
    "SelfVerifier",
    "VerificationResult",
    "Commitment",
    "ViolationType",
    "CommitmentType",
]