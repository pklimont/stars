from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RenderedPattern:
    lines: list[str]

    def as_text(self) -> str:
        return "\n".join(self.lines)
