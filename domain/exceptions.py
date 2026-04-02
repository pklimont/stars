class PatternError(Exception):
    """Base exception for pattern-related errors."""


class InvalidPatternParameterError(PatternError):
    """Raised when a pattern receives invalid input parameters."""


class UnsupportedPatternError(PatternError):
    """Raised when the requested pattern strategy is not supported."""
