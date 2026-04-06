
from __future__ import annotations
import math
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
        _validate_positive("size", self.size)
        _validate_symbol(self.even_row_token)
        _validate_symbol(self.odd_row_token)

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


@dataclass(frozen=True)
class SymmetricTriangle1PatternStrategy(PatternStrategy):
    height: int = 5
    symbol: str = "*"

    def __post_init__(self) -> None:
        _validate_positive("height", self.height)
        _validate_symbol(self.symbol)

    def generate(self) -> RenderedPattern:
        growing = [self.symbol * (2 * row + 1) for row in range(self.height)]
        shrinking = [self.symbol * (2 * row + 1) for row in range(self.height - 2, -1, -1)]
        return RenderedPattern(lines=growing + shrinking)

@dataclass(frozen=True)
class SymmetricTriangle2PatternStrategy(PatternStrategy):
    height: int = 5
    symbol: str = "*"

    def __post_init__(self) -> None:
        _validate_positive("height", self.height)
        _validate_symbol(self.symbol)

    def generate(self) -> RenderedPattern:
        growing = [self.symbol * (row + 1) for row in range(self.height)]
        shrinking = [self.symbol * row for row in range(self.height - 1, 0, -1)]
        return RenderedPattern(lines=growing + shrinking)

@dataclass(frozen=True)
class SeparatedLinesPatternStrategy(PatternStrategy):
    width: int = 7
    gap: int = 3
    symbol: str = "*"

    def __post_init__(self) -> None:
        _validate_positive("width", self.width)
        _validate_positive("gap", self.gap)
        _validate_symbol(self.symbol)

    def generate(self) -> RenderedPattern:
        line = self.symbol * self.width
        empty_lines = [""] * self.gap

        return RenderedPattern(lines=[line] + empty_lines + [line])

@dataclass(frozen=True)
class ParametricEllipseGridPatternStrategy(PatternStrategy):
    semi_major_axis: int
    semi_minor_axis: int
    symbol: str = "*"
    background: str = " "
    steps: int = 360
    x_scale: float = 3

    def __post_init__(self) -> None:
        _validate_positive("semi_major_axis", self.semi_minor_axis)
        _validate_positive("semi_minor_axis", self.semi_minor_axis)
        _validate_symbol(self.symbol)

    def generate(self) -> RenderedPattern:
        width = int(2 * self.semi_major_axis * self.x_scale) + 1
        height = 2 * self.semi_minor_axis + 1

        center_x = width // 2
        center_y = self.semi_minor_axis


        ellipse_points = set()

        for step in range(self.steps):
            t = 2 * math.pi * step / self.steps

            x = self.semi_major_axis * math.cos(t)
            y = self.semi_minor_axis * math.sin(t)

            col = int(round(center_x + x * self.x_scale))
            row = int(round(center_y - y))

            ellipse_points.add((row, col))


        lines = []

        for row in range(height):
            line = []
            for col in range(width):
                if (row, col) in ellipse_points:
                    line.append(self.symbol)
                else:
                    line.append(self.background)
            lines.append("".join(line))

        return RenderedPattern(lines=lines)


def _validate_positive(name: str, value: int) -> None:
    if value <= 0:
        raise InvalidPatternParameterError(f"{name} must be greater than 0")



def _validate_symbol(symbol: str) -> None:
    if not symbol:
        raise InvalidPatternParameterError("symbol must not be empty")






