from __future__ import annotations

from domain.contracts import PatternRenderer, PatternStrategy


class PatternService:
    """Application service orchestrating generation and rendering."""

    def __init__(self, strategy: PatternStrategy, renderer: PatternRenderer) -> None:
        self._strategy = strategy
        self._renderer = renderer

    def execute(self) -> None:
        pattern = self._strategy.generate()
        self._renderer.render(pattern)
