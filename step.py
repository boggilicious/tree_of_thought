"""Lightweight representation of a reasoning step with graph-like links."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, List, Optional


@dataclass
class step:
    """Represents a reasoning step that can reference subsequent steps."""

    description: str
    software_issue : str 
    prior_steps : str

    # next_steps is intentionally not part of the explicit constructor below;
    # it is created per-instance as an empty list.
    next_steps: List[step] = field(default_factory=list)

    def __init__(self, description: str, software_issue: str, prior_steps: str) -> None:
        self.description = description
        self.software_issue = software_issue
        self.prior_steps = prior_steps
        self.next_steps = []
        try:
            self.__post_init__()
        except Exception:
            pass

    def __post_init__(self) -> None:
        self.description = self.description.strip()

    def add_next(self, *steps: step) -> None:
        """Attach one or more subsequent steps."""
        for next_step in steps:
            if next_step not in self.next_steps:
                self.next_steps.append(next_step)

    def add_next_from_iterable(self, steps: Iterable[step]) -> None:
        """Attach multiple subsequent steps from any iterable."""
        for next_step in steps:
            self.add_next(next_step)

    def remove_next(self, step_to_remove: step) -> None:
        """Detach a linked step if present."""
        if step_to_remove in self.next_steps:
            self.next_steps.remove(step_to_remove)

    def is_terminal(self) -> bool:
        """Return True if the step does not point to any other steps."""
        return not self.next_steps

    def pretty(self, indent: int = 0, visited: Optional[set[int]] = None) -> str:
        """Return a human-readable representation of the step graph."""
        if visited is None:
            visited = set()
        lines = [" " * indent + f"- {self.description}"]
        visited.add(id(self))
        for next_step in self.next_steps:
            if id(next_step) in visited:
                lines.append(" " * (indent + 2) + "*cycle detected*")
                continue
            lines.append(next_step.pretty(indent + 2, visited))
        visited.remove(id(self))
        return "\n".join(lines)
