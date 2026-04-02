from __future__ import annotations

from abc import ABC, abstractmethod

from domain.models import RenderedPattern


class PatternStrategy(ABC):
    """Strategy contract for all text-pattern generators."""

    @abstractmethod
    def generate(self) -> RenderedPattern:
        """Generate a text pattern."""
        raise NotImplementedError


class PatternRenderer(ABC):
    """Renderer contract for displaying or persisting rendered patterns."""

    @abstractmethod
    def render(self, pattern: RenderedPattern) -> None:
        """Render a generated pattern."""
        raise NotImplementedError
