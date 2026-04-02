from __future__ import annotations

from dataclasses import dataclass

from domain.contracts import PatternStrategy
from domain.exceptions import InvalidPatternParameterError
from domain.models import RenderedPattern


@dataclass(frozen=True)
class CheckerboardPatternStrategy(PatternStrategy):
    size: int = 10
    even_row_token: str = "* "
    odd_row_token: str = " *"

    def __post_init__(self) -> None:
        if self.size <= 0:
            raise InvalidPatternParameterError("size must be greater than 0")

    def generate(self) -> RenderedPattern:
        lines = [
            self.even_row_token * self.size if row % 2 == 0 else self.odd_row_token * self.size
            for row in range(self.size)
        ]
        return RenderedPattern(lines=lines)


@dataclass(frozen=True)
class EvenWidthTrianglePatternStrategy(PatternStrategy):
    height: int = 8
    symbol: str = "*"

    def __post_init__(self) -> None:
        _validate_positive("height", self.height)
        _validate_symbol(self.symbol)

    def generate(self) -> RenderedPattern:
        lines = []
        for row in range(self.height):
            width = (row // 2) * 2 + 2
            lines.append(self.symbol * width)
        return RenderedPattern(lines=lines)


@dataclass(frozen=True)
class GrowingTrianglePatternStrategy(PatternStrategy):
    height: int = 6
    symbol: str = "*"

    def __post_init__(self) -> None:
        _validate_positive("height", self.height)
        _validate_symbol(self.symbol)

    def generate(self) -> RenderedPattern:
        return RenderedPattern(lines=[self.symbol * (row + 1) for row in range(self.height)])



def _validate_positive(name: str, value: int) -> None:
    if value <= 0:
        raise InvalidPatternParameterError(f"{name} must be greater than 0")



def _validate_symbol(symbol: str) -> None:
    if not symbol:
        raise InvalidPatternParameterError("symbol must not be empty")
