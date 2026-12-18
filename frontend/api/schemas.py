"""Typed shapes for data coming back from the backend.

Milestone 1 only needs the connection status, which the frontend produces itself.

Response shapes for chat, quiz, planner and documents are deliberately NOT defined
yet. They will be written in later milestones after reading the real StudyAgent
source, so the frontend matches the backend instead of guessing at it.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ConnectionState(str, Enum):
    CONNECTED = "connected"  # health route answered with 2xx
    UNHEALTHY = "unhealthy"  # something answered, but the health route did not return 2xx
    UNREACHABLE = "unreachable"  # nothing answered (not running, wrong URL, timeout)


@dataclass(frozen=True)
class ConnectionStatus:
    state: ConnectionState
    detail: str
    checked_at: float  # time.time() of the check
    http_status: Optional[int] = None
