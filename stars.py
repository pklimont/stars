from abc import ABC, abstractmethod


class Pattern(ABC):
    @abstractmethod
    def generate(self) -> list[str]:
        """Zwraca wzór jako listę linii."""
        raise NotImplementedError


class CheckerboardPattern(Pattern):
    def __init__(self, size: int = 10) -> None:
        self.size = size

    def generate(self) -> list[str]:
        lines = []
        for row in range(self.size):
            if row % 2 == 0:
                lines.append("* " * self.size)
            else:
                lines.append(" *" * self.size)
        return lines


class EvenWidthTrianglePattern(Pattern):
    def __init__(self, height: int = 8) -> None:
        self.height = height

    def generate(self) -> list[str]:
        lines = []
        for row in range(self.height):
            width = (row // 2) * 2 + 2
            lines.append("*" * width)
        return lines


class GrowingTrianglePattern(Pattern):
    def __init__(self, height: int = 6) -> None:
        self.height = height

    def generate(self) -> list[str]:
        return ["*" * (row + 1) for row in range(self.height)]


class ConsoleRenderer:
    def render(self, lines: list[str]) -> None:
        for line in lines:
            print(line)


if __name__ == "__main__":
    pattern = GrowingTrianglePattern(height=6)
    renderer = ConsoleRenderer()
    renderer.render(pattern.generate())
