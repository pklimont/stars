from __future__ import annotations

from pathlib import Path

from domain.contracts import PatternRenderer
from domain.models import RenderedPattern


class ConsolePatternRenderer(PatternRenderer):
    def render(self, pattern: RenderedPattern) -> None:
        print(pattern.as_text())


class FilePatternRenderer(PatternRenderer):
    def __init__(self, output_path: str | Path) -> None:
        self._output_path = Path(output_path)

    def render(self, pattern: RenderedPattern) -> None:
        self._output_path.parent.mkdir(parents=True, exist_ok=True)
        self._output_path.write_text(pattern.as_text(), encoding="utf-8")
