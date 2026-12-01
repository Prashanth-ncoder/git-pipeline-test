"""Bug record model with validation.

A record is valid when it has an ID in the form SEDE-<number>, a non-empty
title, and a status. Blank or malformed values raise ValidationError, so a bad
record never reaches a report.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import Enum

_ID_PATTERN = re.compile(r"^SEDE-\d+(?: \(.+\))?$")


class ValidationError(ValueError):
    """Raised when a bug record breaks a rule."""


class Status(str, Enum):
    FAIL = "Fail"
    PARTLY = "Partly reproduced"
    PASS = "Pass"
    BLOCKED = "Blocked"
    INCONCLUSIVE = "Inconclusive"


@dataclass(frozen=True)
class Bug:
    """One client P1 item."""

    bug_id: str
    title: str
    status: Status
    area: str = ""
    steps: tuple[str, ...] = field(default_factory=tuple)
    expected: str = ""
    actual: str = ""
    evidence: str = ""

    def __post_init__(self) -> None:
        if not _ID_PATTERN.match(self.bug_id):
            raise ValidationError(f"bug_id must look like SEDE-123, got {self.bug_id!r}")
        if not self.title.strip():
            raise ValidationError(f"{self.bug_id}: title must not be blank")
        if not isinstance(self.status, Status):
            raise ValidationError(f"{self.bug_id}: status must be a Status value")
